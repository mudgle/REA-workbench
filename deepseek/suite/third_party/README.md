# Third-party notice — EDC15P Web

## VAGEDC15Logger

The X-ray tab includes the Bosch measurement-number catalogue derived from:

- Repository: https://github.com/moffa13/VAGEDC15Logger
- Pinned commit: `dc36322d6943bc3f4d8c4872f3335a24e4260cd8`
- File used: `common/message_numbers.txt`
- Local copy: `third_party/vagedc15logger/message_numbers.txt` (unmodified)
- Licence: GNU General Public License v3.0 (see `third_party/vagedc15logger/LICENSE`)

The browser lookup `xray_msgcat.js` is generated from that text source.

## VAGEDC15LoggerPatcher

The in-browser message→RAM map extractor was ported from the format and
signature used by:

- Repository: https://github.com/moffa13/VAGEDC15LoggerPatcher
- Pinned commit: `4c3f45fe700d2e7905f390f9de15a1d3f0f35f39`
- Reference function: `EDC15FilePatch::getMessageToRamAddrFromMap()`
- Licence: GNU General Public License v3.0 (text at `third_party/vagedc15logger-patcher/LICENSE`)

## Licence scope

The EDC15P Web suite (`deepseek/suite`) includes the GPLv3 material above.
If you redistribute a modified version of that combined suite, comply with
GPLv3: provide the complete corresponding source, keep the licence and notices,
license the combined work under GPLv3, and provide no additional restrictions.
The root of the wider REA Workbench repository is not relicensed by this notice.

This notice is provenance/attribution, not legal advice. Consult the licence
texts and, for commercial redistribution, a qualified professional.
