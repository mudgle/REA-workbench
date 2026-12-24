import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.lang.Register;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.mem.Memory;
import java.math.BigInteger;

public class SeedCK extends GhidraScript {
    private Register d0, d1, d2, d3;

    @Override
    public void run() throws Exception {
        d0 = currentProgram.getRegister("DPP0");
        d1 = currentProgram.getRegister("DPP1");
        d2 = currentProgram.getRegister("DPP2");
        d3 = currentProgram.getRegister("DPP3");

        // Default: active application bank 2 (DPP0/1/2 = 0x3C/0x3D/0x3E, DPP3 = 3).
        setRange(0x80000L, 0xFFFFFL, 0x3C, 0x3D, 0x3E, 3);

        // App entry code runs with active-bank DPPs until its setup changes them.
        // App setup/main (0x88764 onward) uses DPP0=0, DPP1=0, DPP2=2, DPP3=3.
        setRange(0x88764L, 0x8FFFFL, 0x0, 0x0, 0x2, 3);

        // Boot entry starts with DPP0=0, DPP1=1, DPP2=0x24, DPP3=3.
        // The flash CRC area at 0x914D0 has DPP0=0x3C, DPP1=0x3D, DPP2=0x24;
        // by 0x91562 DPP2 has become 0x3E.
        setRange(0x91002L, 0x914CFL, 0x0, 0x1, 0x24, 3);
        setRange(0x914D0L, 0x91561L, 0x3C, 0x3D, 0x24, 3);
        setRange(0x91564L, 0x919FFL, 0x3C, 0x3D, 0x3E, 3);

        // Known application entry points.
        seed(0x8864CL, "app_entry");
        seed(0x8E060L, "app_main");
        seed(0x91002L, "boot_entry");
        seed(0x914D0L, "boot_flash_crc");
        seed(0x915AAL, "boot_os_setup");
        seed(0x918FCL, "boot_app_crc_launch");

        // Task table functions from active bank 2 and backup bank 3.
        int created = 0;
        int skipped = 0;
        for (int bank = 0; bank < 2; bank++) {
            long base = (bank == 0) ? 0xF04A4L : 0xD04A4L;
            for (int i = 0; i < 83; i++) {
                Address rec = toAddr(base + (long) i * 12L);
                int seg = readWord(rec.add(10));
                int mainOff = readWord(rec.add(4));
                int initOff = readWord(rec.add(8));
                long mainAddr = ((long) seg << 16) | (long) mainOff;
                long initAddr = ((long) seg << 16) | (long) initOff;
                if (isFlash(mainAddr)) {
                    if (seed(mainAddr, String.format("task%02d_main", i))) created++; else skipped++;
                }
                if (isFlash(initAddr)) {
                    if (seed(initAddr, String.format("task%02d_init", i))) created++; else skipped++;
                }
            }
        }
        println("Seed pass complete; functions=" + currentProgram.getFunctionManager().getFunctionCount()
                + " new=" + created + " skipped=" + skipped);
    }

    private int readWord(Address a) throws Exception {
        return currentProgram.getMemory().getShort(a) & 0xFFFF;
    }

    private boolean isFlash(long a) {
        return a >= 0x80000L && a <= 0xFFFFFL && currentProgram.getMemory().contains(toAddr(a));
    }

    private boolean seed(long a, String name) throws Exception {
        Address addr = toAddr(a);
        if (!currentProgram.getMemory().contains(addr)) {
            return false;
        }
        if (getFunctionAt(addr) != null) {
            return false;
        }
        disassemble(addr);
        Instruction ins = getInstructionAt(addr);
        if (ins == null) {
            return false;
        }
        Function f = createFunction(addr, name);
        if (f == null) {
            return false;
        }
        return true;
    }

    private void setRange(long start, long end, int v0, int v1, int v2, int v3) throws Exception {
        Address s = toAddr(start);
        Address e = toAddr(end);
        currentProgram.getProgramContext().setValue(d0, s, e, BigInteger.valueOf(v0));
        currentProgram.getProgramContext().setValue(d1, s, e, BigInteger.valueOf(v1));
        currentProgram.getProgramContext().setValue(d2, s, e, BigInteger.valueOf(v2));
        currentProgram.getProgramContext().setValue(d3, s, e, BigInteger.valueOf(v3));
    }
}
