#!/usr/bin/env python3
"""
Read-only CAN switch/button finder for a Tactrix OpenPort 2.0 (or any J2534
PassThru interface that supports raw CAN).

It connects to the OBD-II CAN pins (6/14) through a J2534 DLL, receives *all*
11-bit CAN IDs on a raw CAN channel, and compares short stable-baseline windows
with windows in which you hold a button or pedal.

Output is a list of CAN-ID / payload-byte / bit candidates.  It does not write
anything to the vehicle bus and does not read or write ECU memory.

Important distinction: this finds CAN frames and bits, not RAM addresses such as
0xC36E/0xC374 inside the engine ECU.  A CAN bit is useful for a multimap trigger
only after you map it to the ECU's receive buffer or to a RAM mirror in the
firmware.

Examples:
    py -3 openport_can_switch_sniffer.py --list-providers
    py -3 openport_can_switch_sniffer.py
    py -3 openport_can_switch_sniffer.py --capture 5 --baseline 2
    py -3 openport_can_switch_sniffer.py --dll "C:/.../op20pt32.dll"
    py -3 openport_can_switch_sniffer.py --label clutch
    py -3 openport_can_switch_sniffer.py --selftest

Tested only against its synthetic self-test here; a real OpenPort/J2534 driver
and vehicle are required for live use.
"""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import re
import struct
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

CAN = 0x05                    # J2534 raw CAN protocol
PASS_FILTER = 1               # J2534 PASS_FILTER
STATUS_NOERROR = 0x00
ERR_TIMEOUT = 0x09
ERR_BUFFER_EMPTY = 0x10
ERR_BUFFER_OVERFLOW = 0x12
CLEAR_RX_BUFFER = 0x08        # J2534 IOCTL
CAN_ID_BOTH = 0x0800          # J2534 ConnectFlag: 11-bit and 29-bit CAN
CAN_29BIT_ID = 0x0100         # J2534 RxStatus/TxFlag bit
MAX_CAN_PAYLOAD = 8           # Classic CAN; OpenPort 2.0 is not CAN-FD
DEFAULT_BAUD = 500000
POINTER_BITS = struct.calcsize("P") * 8


# ---------------------------------------------------------------------------
# J2534 ABI
# ---------------------------------------------------------------------------

class PassThruMsg(ctypes.Structure):
    _fields_ = [
        ("ProtocolID", ctypes.c_ulong),
        ("RxStatus", ctypes.c_ulong),
        ("TxFlags", ctypes.c_ulong),
        ("Timestamp", ctypes.c_ulong),
        ("DataSize", ctypes.c_ulong),
        ("ExtraDataIndex", ctypes.c_ulong),
        ("Data", ctypes.c_ubyte * 4128),
    ]


ERROR_NAMES = {
    0x00: "STATUS_NOERROR",
    0x01: "ERR_NOT_SUPPORTED",
    0x02: "ERR_INVALID_CHANNEL_ID",
    0x03: "ERR_INVALID_PROTOCOL_ID",
    0x04: "ERR_NULL_PARAMETER",
    0x06: "ERR_INVALID_FLAGS",
    0x07: "ERR_FAILED",
    0x08: "ERR_DEVICE_NOT_CONNECTED",
    0x09: "ERR_TIMEOUT",
    0x0A: "ERR_INVALID_MSG",
    0x0B: "ERR_INVALID_TIME_INTERVAL",
    0x0C: "ERR_EXCEEDED_LIMIT",
    0x0D: "ERR_INVALID_MSG_ID",
    0x0E: "ERR_DEVICE_IN_USE",
    0x0F: "ERR_INVALID_IOCTL_ID",
    0x10: "ERR_BUFFER_EMPTY",
    0x11: "ERR_BUFFER_FULL",
    0x12: "ERR_BUFFER_OVERFLOW",
    0x13: "ERR_PIN_INVALID",
    0x14: "ERR_CHANNEL_IN_USE",
    0x15: "ERR_MSG_PROTOCOL_ID",
    0x16: "ERR_INVALID_FILTER_ID",
    0x17: "ERR_NO_FLOW_CONTROL",
    0x18: "ERR_NOT_UNIQUE",
    0x19: "ERR_INVALID_BAUDRATE",
    0x1A: "ERR_INVALID_DEVICE_ID",
}


def error_name(code: int) -> str:
    return ERROR_NAMES.get(int(code), "UNKNOWN_ERROR")


class J2534Error(Exception):
    def __init__(self, call: str, code: int, detail: str = ""):
        self.call = call
        self.code = int(code)
        self.detail = detail
        text = f"{call} failed: {error_name(code)} (0x{self.code:02X})"
        if detail:
            text += f" — {detail}"
        super().__init__(text)


class J2534Dll:
    """Minimal ctypes binding for the 14 SAE J2534-1 PassThru calls."""

    def __init__(self, path: str):
        if os.name != "nt":
            raise RuntimeError("This script uses the Windows J2534 DLLs.")
        if ctypes.sizeof(PassThruMsg) != 4152:
            raise RuntimeError(
                "Unexpected ctypes PASSTHRU_MSG size "
                f"{ctypes.sizeof(PassThruMsg)}; expected 4152 on Windows."
            )
        self.path = str(Path(path))
        self._dll_dir = None
        if hasattr(os, "add_dll_directory"):
            try:
                self._dll_dir = os.add_dll_directory(
                    str(Path(path).resolve().parent)
                )
            except OSError:
                self._dll_dir = None
        try:
            self.dll = ctypes.WinDLL(self.path)
        except OSError as exc:
            raise J2534Error(
                "LoadLibrary",
                0x07,
                f"{path!s} — {exc}. "
                + (
                    "The official Tactrix OpenPort 2.0 J2534 DLL is 32-bit; "
                    "run this script with 32-bit Python, or point --dll at a "
                    "64-bit J2534 DLL for the same interface."
                    if POINTER_BITS == 64
                    else "Check the driver installation and DLL path."
                ),
            ) from exc
        self._bind()

    def _bind(self) -> None:
        c_u = ctypes.c_ulong
        c_msg_p = ctypes.POINTER(PassThruMsg)
        self.dll.PassThruOpen.argtypes = [ctypes.c_void_p, ctypes.POINTER(c_u)]
        self.dll.PassThruOpen.restype = c_u
        self.dll.PassThruClose.argtypes = [c_u]
        self.dll.PassThruClose.restype = c_u
        self.dll.PassThruConnect.argtypes = [
            c_u, c_u, c_u, c_u, ctypes.POINTER(c_u)
        ]
        self.dll.PassThruConnect.restype = c_u
        self.dll.PassThruDisconnect.argtypes = [c_u]
        self.dll.PassThruDisconnect.restype = c_u
        self.dll.PassThruReadMsgs.argtypes = [
            c_u, c_msg_p, ctypes.POINTER(c_u), c_u
        ]
        self.dll.PassThruReadMsgs.restype = c_u
        self.dll.PassThruStartMsgFilter.argtypes = [
            c_u, c_u, c_msg_p, c_msg_p, c_msg_p, ctypes.POINTER(c_u)
        ]
        self.dll.PassThruStartMsgFilter.restype = c_u
        self.dll.PassThruStopMsgFilter.argtypes = [c_u, c_u]
        self.dll.PassThruStopMsgFilter.restype = c_u
        self.dll.PassThruIoctl.argtypes = [
            c_u, c_u, ctypes.c_void_p, ctypes.c_void_p
        ]
        self.dll.PassThruIoctl.restype = c_u
        self.dll.PassThruGetLastError.argtypes = [ctypes.c_char_p]
        self.dll.PassThruGetLastError.restype = c_u
        self.dll.PassThruReadVersion.argtypes = [
            c_u, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p
        ]
        self.dll.PassThruReadVersion.restype = c_u

    def last_error(self) -> str:
        buf = ctypes.create_string_buffer(512)
        try:
            rc = self.dll.PassThruGetLastError(buf)
            if rc == STATUS_NOERROR:
                return buf.value.decode("ascii", errors="replace").strip()
        except Exception:
            pass
        return ""

    def call(self, name: str, rc: int) -> None:
        if rc != STATUS_NOERROR:
            raise J2534Error(name, rc, self.last_error())


@dataclass
class Provider:
    name: str
    vendor: str
    library: str
    can: str = ""
    iso15765: str = ""


def _registry_providers() -> List[Provider]:
    """Enumerate J2534 providers from the standard Windows registry locations."""
    try:
        import winreg
    except ImportError:
        return []
    out: List[Provider] = []
    seen: Set[str] = set()
    hives = [("HKLM", winreg.HKEY_LOCAL_MACHINE), ("HKCU", winreg.HKEY_CURRENT_USER)]
    subkeys = [
        r"SOFTWARE\PassThruSupport.04.04",
        r"SOFTWARE\WOW6432Node\PassThruSupport.04.04",
    ]
    for hive_name, hive in hives:
        for sub in subkeys:
            try:
                root = winreg.OpenKey(hive, sub)
            except OSError:
                continue
            try:
                i = 0
                while True:
                    try:
                        name = winreg.EnumKey(root, i)
                        i += 1
                    except OSError:
                        break
                    try:
                        k = winreg.OpenKey(root, name)
                    except OSError:
                        continue
                    vals: Dict[str, str] = {}
                    try:
                        for v in ("FunctionLibrary", "Vendor", "Device", "CAN", "ISO15765"):
                            try:
                                vals[v] = str(winreg.QueryValueEx(k, v)[0])
                            except OSError:
                                vals[v] = ""
                    finally:
                        winreg.CloseKey(k)
                    lib = vals["FunctionLibrary"]
                    key = (hive_name + "\\" + sub + "\\" + name).lower()
                    dupe_key = lib.lower() if lib else key
                    if dupe_key in seen:
                        continue
                    seen.add(dupe_key)
                    out.append(Provider(name=name, vendor=vals["Vendor"], library=lib,
                                        can=vals["CAN"], iso15765=vals["ISO15765"]))
            finally:
                winreg.CloseKey(root)
    return out


def _known_openport_paths() -> List[str]:
    paths = [
        r"C:\Program Files (x86)\OpenECU\OpenPort 2.0\drivers\openport 2.0\op20pt32.dll",
        r"C:\Program Files\OpenECU\OpenPort 2.0\drivers\openport 2.0\op20pt32.dll",
        r"C:\Program Files (x86)\Tactrix\OpenPort 2.0\drivers\openport 2.0\op20pt32.dll",
        r"C:\Program Files\Tactrix\OpenPort 2.0\drivers\openport 2.0\op20pt32.dll",
        r"C:\Program Files (x86)\OpenECU\OpenPort 2.0\op20pt32.dll",
        r"C:\Program Files\OpenECU\OpenPort 2.0\op20pt32.dll",
    ]
    return [p for p in paths if Path(p).is_file()]


def _is_openport(p: Provider) -> bool:
    text = f"{p.name} {p.vendor} {p.library}".lower()
    return any(s in text for s in ("openport", "tactrix", "op20", "openport-j2534"))


def list_providers() -> None:
    providers = _registry_providers()
    print("J2534 providers registered on this PC:")
    if not providers:
        print("  (none)")
    for i, p in enumerate(providers, 1):
        mark = "  <-- OpenPort match" if _is_openport(p) else ""
        print(f"  [{i}] {p.vendor or p.name} | {p.name} | CAN={p.can or '?'} "
              f"ISO15765={p.iso15765 or '?'}{mark}")
        print(f"      {p.library}")
    print()
    paths = _known_openport_paths()
    if paths:
        print("Common OpenPort DLL paths present:")
        for p in paths:
            print(" ", p)
    else:
        print("No OpenPort DLL found at the usual installation paths.")
        print("Use --dll PATH if it is installed elsewhere.")
    print(f"Interpreter: {POINTER_BITS}-bit Python; official OpenPort 2.0 J2534 DLL is typically 32-bit.")


# ---------------------------------------------------------------------------
# J2534 raw-CAN session
# ---------------------------------------------------------------------------

class CanSession:
    def __init__(self, dll_path: str, baud: int = DEFAULT_BAUD, both_ids: bool = False):
        self.j = J2534Dll(dll_path)
        self.baud = int(baud)
        self.both_ids = bool(both_ids)
        self.device_id = ctypes.c_ulong(0)
        self.channel_id = ctypes.c_ulong(0)
        self.filter_id = ctypes.c_ulong(0)
        self.opened = False
        self.connected = False
        self.filtered = False

    def __enter__(self) -> "CanSession":
        try:
            self.open()
            self.connect()
            self.set_filter()
        except Exception:
            self.close()
            raise
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()

    def open(self) -> None:
        self.j.call("PassThruOpen", self.j.dll.PassThruOpen(
            None, ctypes.byref(self.device_id)
        ))
        self.opened = True
        self._print_version()

    def _print_version(self) -> None:
        try:
            fw = ctypes.create_string_buffer(80)
            dllv = ctypes.create_string_buffer(80)
            api = ctypes.create_string_buffer(80)
            rc = self.j.dll.PassThruReadVersion(
                self.device_id, fw, dllv, api
            )
            if rc == STATUS_NOERROR:
                print(f"J2534: firmware {fw.value.decode('ascii', 'replace')} | "
                      f"DLL {dllv.value.decode('ascii', 'replace')} | "
                      f"API {api.value.decode('ascii', 'replace')}")
        except Exception:
            pass

    def connect(self) -> None:
        flags = CAN_ID_BOTH if self.both_ids else 0
        rc = self.j.dll.PassThruConnect(
            self.device_id, CAN, flags, self.baud, ctypes.byref(self.channel_id)
        )
        self.j.call("PassThruConnect(raw CAN)", rc)
        self.connected = True
        print(f"Raw CAN channel open: {self.baud} bit/s, "
              f"{'11+29-bit' if self.both_ids else '11-bit'} IDs, "
              "receive-only (no PassThruWriteMsgs).")

    def set_filter(self) -> None:
        # J2534 raw-CAN filter header is four bytes: the CAN ID (big-endian).
        # A zero mask passes every ID.  A PASS_FILTER is required; without a
        # filter, standard J2534 drivers deliver nothing.
        # Some J2534 implementations dislike an all-zero mask, so fall back to
        # a mask that covers the full standard-ID space.
        mask_values = [0x00000000]
        mask_values.append(0x1FFFFFFF if self.both_ids else 0x000007FF)
        last_rc = None
        last_detail = ""
        for mask_value in mask_values:
            mask = PassThruMsg()
            mask.ProtocolID = CAN
            mask.TxFlags = 0
            mask.DataSize = 4
            mask.Data[:4] = (ctypes.c_ubyte * 4)(*mask_value.to_bytes(4, "big"))
            pattern = PassThruMsg()
            pattern.ProtocolID = CAN
            pattern.TxFlags = 0
            pattern.DataSize = 4
            pattern.Data[:4] = (ctypes.c_ubyte * 4)(0, 0, 0, 0)
            rc = self.j.dll.PassThruStartMsgFilter(
                self.channel_id, PASS_FILTER,
                ctypes.byref(mask), ctypes.byref(pattern), None,
                ctypes.byref(self.filter_id),
            )
            if rc == STATUS_NOERROR:
                self.filtered = True
                return
            last_rc = rc
            last_detail = self.j.last_error()
        raise J2534Error("PassThruStartMsgFilter(PASS_FILTER)", last_rc, last_detail)

    def clear_rx(self) -> None:
        if not self.connected:
            return
        rc = self.j.dll.PassThruIoctl(
            self.channel_id, CLEAR_RX_BUFFER, None, None
        )
        if rc != STATUS_NOERROR:
            # Some third-party drivers reject CLEAR_RX_BUFFER; not fatal.
            pass

    def read(self, timeout_ms: int = 50, max_msgs: int = 128) -> Tuple[List[dict], bool]:
        """Return (frames, overflow).  Frames are decoded from raw-CAN msgs."""
        arr = (PassThruMsg * int(max_msgs))()
        n = ctypes.c_ulong(int(max_msgs))
        rc = self.j.dll.PassThruReadMsgs(
            self.channel_id, arr, ctypes.byref(n), int(timeout_ms)
        )
        overflow = rc == ERR_BUFFER_OVERFLOW
        if rc not in (STATUS_NOERROR, ERR_TIMEOUT, ERR_BUFFER_EMPTY, ERR_BUFFER_OVERFLOW):
            self.j.call("PassThruReadMsgs", rc)
        if rc in (ERR_TIMEOUT, ERR_BUFFER_EMPTY):
            return [], False
        count = min(int(n.value), int(max_msgs))
        frames = []
        for i in range(count):
            m = arr[i]
            size = int(m.DataSize)
            if size < 4:
                continue
            raw = bytes(m.Data[:size])
            # Raw CAN header: 4-byte big-endian identifier followed by payload.
            can_id = int.from_bytes(raw[:4], "big") & 0x1FFFFFFF
            extra = int(m.ExtraDataIndex)
            if 4 <= extra <= size:
                size = extra
            payload = raw[4:size]
            if len(payload) > MAX_CAN_PAYLOAD:
                payload = payload[:MAX_CAN_PAYLOAD]
            frames.append({
                "id": can_id,
                "payload": payload,
                "extended": bool(int(m.RxStatus) & CAN_29BIT_ID),
                "rxstatus": int(m.RxStatus),
            })
        return frames, overflow

    def close(self) -> None:
        try:
            if self.filtered:
                try:
                    self.j.dll.PassThruStopMsgFilter(self.channel_id, self.filter_id)
                except Exception:
                    pass
                self.filtered = False
        finally:
            try:
                if self.connected:
                    self.j.dll.PassThruDisconnect(self.channel_id)
                    self.connected = False
            finally:
                if self.opened:
                    try:
                        self.j.dll.PassThruClose(self.device_id)
                    except Exception:
                        pass
                    self.opened = False


# ---------------------------------------------------------------------------
# Signal statistics and comparison
# ---------------------------------------------------------------------------

@dataclass
class SignalStats:
    """Bitwise observations for one (CAN ID, payload length) stream.

    seen1[i] has bits that were seen as 1 in byte i.
    seen0[i] has bits that were seen as 0 in byte i.
    A bit is baseline-stable when it was never seen as both 0 and 1.
    """

    count: int = 0
    seen1: List[int] = field(default_factory=list)
    seen0: List[int] = field(default_factory=list)
    last: bytes = b""

    def add(self, payload: bytes) -> None:
        if not self.seen1:
            self.seen1 = [0] * len(payload)
            self.seen0 = [0] * len(payload)
        if len(payload) != len(self.seen1):
            return
        self.count += 1
        self.last = payload
        for i, b in enumerate(payload):
            self.seen1[i] |= b
            self.seen0[i] |= (~b) & 0xFF


def add_frame(stats: Dict[Tuple[int, int], SignalStats], frame: dict) -> None:
    payload = frame["payload"]
    key = (int(frame["id"]), len(payload))
    st = stats.get(key)
    if st is None:
        st = SignalStats()
        stats[key] = st
    st.add(payload)


def compare_stats(base: Dict[Tuple[int, int], SignalStats],
                  event: Dict[Tuple[int, int], SignalStats]) -> Tuple[List[dict], List[dict]]:
    """Return (candidate stable bits, new streams).

    Candidate: a bit that was constant in the baseline window and was seen with
    the opposite value at least once during the event window.  This catches both
    held/latching signals (changed at the end) and momentary pulses.
    """
    candidates: List[dict] = []
    new_streams: List[dict] = []
    for key, es in event.items():
        bs = base.get(key)
        can_id, length = key
        if bs is None:
            new_streams.append({"can_id": can_id, "length": length, "frames": es.count})
            continue
        if bs.seen1 == [] or es.seen1 == []:
            continue
        for byte_i in range(min(length, len(bs.seen1), len(es.seen1))):
            b1 = bs.seen1[byte_i]
            b0 = bs.seen0[byte_i]
            stable0 = (~b1) & 0xFF   # was always 0 in baseline
            stable1 = (~b0) & 0xFF   # was always 1 in baseline
            diff = (stable0 & es.seen1[byte_i]) | (stable1 & es.seen0[byte_i])
            if not diff:
                continue
            for bit in range(8):
                mask = 1 << bit
                if not (diff & mask):
                    continue
                base_val = 1 if (stable1 & mask) else 0
                end_val = 1 if (es.last[byte_i] & mask) else 0
                candidates.append({
                    "can_id": can_id,
                    "length": length,
                    "byte": byte_i,
                    "bit": bit,
                    "baseline": base_val,
                    "observed": 1 - base_val,
                    "end_value": end_val,
                    "changed_at_end": end_val != base_val,
                })
    candidates.sort(key=lambda c: (c["can_id"], c["byte"], c["bit"]))
    new_streams.sort(key=lambda c: (c["can_id"], c["length"]))
    return candidates, new_streams


def collect_for(session: CanSession, seconds: float) -> Tuple[Dict[Tuple[int, int], SignalStats], int]:
    stats: Dict[Tuple[int, int], SignalStats] = {}
    total = 0
    end = time.monotonic() + max(0.05, float(seconds))
    while True:
        now = time.monotonic()
        if now >= end:
            break
        timeout = min(50, max(1, int((end - now) * 1000)))
        frames, overflow = session.read(timeout_ms=timeout)
        for f in frames:
            add_frame(stats, f)
            total += 1
        if overflow:
            # The driver still delivers the surviving messages. Keep draining.
            pass
    return stats, total


def _fmt_payload(p: bytes) -> str:
    return " ".join(f"{b:02X}" for b in p) if p else "(0 bytes)"


def render_report(label: str, base: Dict[Tuple[int, int], SignalStats],
                  event: Dict[Tuple[int, int], SignalStats],
                  base_frames: int, event_frames: int,
                  baseline_s: float, capture_s: float,
                  max_print: int = 80) -> Tuple[str, List[dict], List[dict]]:
    candidates, new_streams = compare_stats(base, event)
    lines: List[str] = []
    lines.append("")
    lines.append(f"=== Event: {label} ===")
    lines.append(f"Baseline {baseline_s:.2f}s: {base_frames} CAN frames, "
                 f"{len(base)} (ID,length) streams")
    lines.append(f"Capture  {capture_s:.2f}s: {event_frames} CAN frames, "
                 f"{len(event)} streams")
    if not base_frames:
        lines.append("WARNING: no CAN traffic in baseline. Check ignition, baud rate, "
                     "OBD pins 6/14 and whether this car exposes CAN on the diagnostic socket.")
    if not event_frames:
        lines.append("WARNING: no CAN traffic during capture.")
    if not candidates:
        lines.append("No baseline-stable bit changed in this window.")
    else:
        lines.append("Candidate changed bits (bit 0 = least-significant bit of each payload byte):")
        # Group by stream for a useful baseline -> end payload line.
        groups: Dict[Tuple[int, int], List[dict]] = {}
        for c in candidates:
            groups.setdefault((c["can_id"], c["length"]), []).append(c)
        nprinted = 0
        for (can_id, length), group in sorted(groups.items()):
            bs = base.get((can_id, length))
            es = event.get((can_id, length))
            lines.append(
                f"  CAN 0x{can_id:03X}  len {length}   "
                f"{_fmt_payload(bs.last if bs else b'')} -> "
                f"{_fmt_payload(es.last if es else b'')}"
            )
            for c in group:
                if nprinted >= max_print:
                    lines.append("  ... output truncated; full list is in the JSON report.")
                    break
                where = "held at end" if c["changed_at_end"] else "pulse/transient"
                lines.append(
                    f"      byte {c['byte']} bit {c['bit']}  "
                    f"{c['baseline']} -> {c['observed']}  [{where}]"
                )
                nprinted += 1
            if nprinted >= max_print:
                break
        lines.append("")
        lines.append("Interpretation aid: byte indices are 0-based from the first payload byte.")
        lines.append("Candidate bit = bit that stayed constant during baseline and changed "
                     "during the labelled window. Repeat the test to separate a real input "
                     "from incidental traffic.")
    if new_streams:
        lines.append("")
        lines.append("New (ID,length) streams seen only during capture:")
        for n in new_streams[:max_print]:
            lines.append(f"  CAN 0x{n['can_id']:03X} len {n['length']}  "
                         f"({n['frames']} frames)")
        if len(new_streams) > max_print:
            lines.append(f"  ... {len(new_streams) - max_print} more in the JSON report.")
    return "\n".join(lines), candidates, new_streams


# ---------------------------------------------------------------------------
# Self-test (no hardware)
# ---------------------------------------------------------------------------

def selftest() -> int:
    base: Dict[Tuple[int, int], SignalStats] = {}
    event: Dict[Tuple[int, int], SignalStats] = {}
    for _ in range(5):
        add_frame(base, {"id": 0x388, "payload": bytes([0x00, 0x00, 0x00, 0x00])})
        # This second stream has a changing baseline bit 0; it must not be reported.
        add_frame(base, {"id": 0x100, "payload": bytes([0xAA, 0x00])})
        add_frame(base, {"id": 0x100, "payload": bytes([0xAB, 0x00])})
    add_frame(event, {"id": 0x388, "payload": bytes([0x00, 0x00, 0x01, 0x00])})
    add_frame(event, {"id": 0x100, "payload": bytes([0xAA, 0x01])})
    add_frame(event, {"id": 0x200, "payload": bytes([0x11])})  # new stream
    cand, new = compare_stats(base, event)
    got = {(c["can_id"], c["byte"], c["bit"], c["baseline"], c["observed"], c["changed_at_end"])
           for c in cand}
    expect = {
        (0x388, 2, 0, 0, 1, True),
        (0x100, 1, 0, 0, 1, True),
    }
    print("Selftest: baseline-unstable bits ignored; held bits and new stream detected.")
    print("Candidates:", cand)
    print("New streams:", new)
    if got != expect:
        print("FAILED: expected", expect, "got", got)
        return 1
    if [n["can_id"] for n in new] != [0x200]:
        print("FAILED: new stream not detected")
        return 1
    # A transient pulse that is already back at baseline by the end must still be reported.
    event2: Dict[Tuple[int, int], SignalStats] = {}
    add_frame(event2, {"id": 0x388, "payload": bytes([0x00, 0x00, 0x01, 0x00])})
    add_frame(event2, {"id": 0x388, "payload": bytes([0x00, 0x00, 0x00, 0x00])})
    c2, _ = compare_stats(base, event2)
    if not any(c["can_id"] == 0x388 and c["byte"] == 2 and c["bit"] == 0 and not c["changed_at_end"] for c in c2):
        print("FAILED: transient pulse not detected")
        return 1
    print("Selftest PASS")
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def _prompt_label(default: str = "") -> Optional[str]:
    prompt = "Label for next capture (clutch, brake, throttle, SET, AC, ...; blank quits)"
    if default:
        prompt += f" [{default}]"
    try:
        text = input(prompt + ": ").strip()
    except EOFError:
        return None
    if not text:
        return default if default else None
    return text


def _save_report(report_dir: Path, label: str, payload: dict) -> Path:
    report_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", label).strip("_") or "event"
    path = report_dir / f"{stamp}_{safe[:48]}.json"
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def _make_report(label: str, base: Dict[Tuple[int, int], SignalStats],
                 event: Dict[Tuple[int, int], SignalStats], base_frames: int,
                 event_frames: int, baseline_s: float, capture_s: float,
                 candidates: List[dict], new_streams: List[dict],
                 baud: int) -> dict:
    return {
        "tool": "openport-can-sniffer",
        "version": 1,
        "event": label,
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
        "baud": baud,
        "baseline_seconds": baseline_s,
        "capture_seconds": capture_s,
        "baseline_frames": base_frames,
        "capture_frames": event_frames,
        "baseline_streams": len(base),
        "capture_streams": len(event),
        "bit_numbering": "bit 0 = least-significant bit of each payload byte; byte 0 = first payload byte",
        "candidates": candidates,
        "new_streams": new_streams,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        description="Read-only OpenPort 2.0 / J2534 CAN switch finder. "
                    "Logs stable baseline bits that change while you hold a control."
    )
    ap.add_argument("--dll", metavar="PATH", help="J2534 DLL path (overrides auto-detect)")
    ap.add_argument("--baud", type=int, default=DEFAULT_BAUD,
                    help=f"CAN baud rate (default {DEFAULT_BAUD}; try 100000/250000/500000)")
    ap.add_argument("--both-ids", action="store_true",
                    help="Set CAN_ID_BOTH on PassThruConnect (11- and 29-bit IDs)")
    ap.add_argument("--baseline", type=float, default=1.5,
                    help="quiet baseline window in seconds (default 1.5)")
    ap.add_argument("--capture", type=float, default=4.0,
                    help="event window in seconds (default 4)")
    ap.add_argument("--label", help="run one labelled event without prompting")
    ap.add_argument("--report-dir", default="can_switch_reports",
                    help="JSON report directory (default ./can_switch_reports)")
    ap.add_argument("--max-print", type=int, default=80,
                    help="max candidate lines to print (default 80)")
    ap.add_argument("--list-providers", action="store_true",
                    help="list registered J2534 providers and exit")
    ap.add_argument("--selftest", action="store_true",
                    help="run synthetic signal-analysis test and exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if args.list_providers:
        list_providers()
        return 0

    providers = _registry_providers()
    path = args.dll
    if not path:
        matches = [p for p in providers if _is_openport(p)]
        if matches:
            path = matches[0].library
        else:
            common = _known_openport_paths()
            if common:
                path = common[0]
            else:
                print("No OpenPort J2534 provider is registered on this PC.", file=sys.stderr)
                print("Registered J2534 providers:", file=sys.stderr)
                if not providers:
                    print("  (none)", file=sys.stderr)
                for p in providers:
                    print(f"  {p.vendor or p.name} | {p.name} | {p.library}", file=sys.stderr)
                print(f"\nInterpreter: {POINTER_BITS}-bit Python.", file=sys.stderr)
                print("Install the Tactrix OpenPort driver, or pass --dll PATH. "
                      "The official OpenPort 2.0 J2534 DLL is normally 32-bit; "
                      "use 32-bit Python with it (or a 64-bit J2534 DLL).", file=sys.stderr)
                print("Use --list-providers to see what is registered.", file=sys.stderr)
                return 2

    print("OpenPort/J2534 CAN switch finder")
    print(f"Python {POINTER_BITS}-bit; DLL: {path}")
    print("Read-only: this script never calls PassThruWriteMsgs.")
    print()
    try:
        session = CanSession(path, baud=args.baud, both_ids=args.both_ids)
        single_label = args.label is not None
        with session:
            report_dir = Path(args.report_dir)
            while True:
                if args.label:
                    label = args.label
                    args.label = None
                else:
                    label = _prompt_label()
                    if label is None:
                        break
                print(f"\nBaseline: {args.baseline:.1f}s — do not touch the controls.")
                session.clear_rx()  # discard any traffic queued while typing
                base, base_frames = collect_for(session, args.baseline)
                print(f"Baseline captured: {base_frames} frames / {len(base)} streams.")
                print(f"GO — press and hold '{label}' for {args.capture:.1f}s...")
                event, event_frames = collect_for(session, args.capture)
                text, candidates, new_streams = render_report(
                    label, base, event, base_frames, event_frames,
                    args.baseline, args.capture, max_print=args.max_print
                )
                print(text)
                report = _make_report(
                    label, base, event, base_frames, event_frames,
                    args.baseline, args.capture, candidates, new_streams, args.baud
                )
                out = _save_report(report_dir, label, report)
                print(f"Report: {out}")
                if single_label:
                    break
                print("Release the control. When ready, enter the next label (blank quits).")
    except J2534Error as exc:
        print(f"\nERROR: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nStopped.")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
