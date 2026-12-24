import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;

public class SeedBootBlock3 extends GhidraScript {
    @Override
    public void run() throws Exception {
        seed(0xFC288L, "flash_boot_block_func3");
        seed(0xFC600L, "flash_boot_block_func4");
        seed(0xFC9DAL, "flash_boot_block_func5");
        println("functions=" + currentProgram.getFunctionManager().getFunctionCount());
    }

    private void seed(long a, String name) throws Exception {
        Address addr = toAddr(a);
        if (getFunctionAt(addr) != null) {
            println("already " + addr);
            return;
        }
        disassemble(addr);
        if (getInstructionAt(addr) == null) {
            println("no instruction " + addr);
            return;
        }
        Function f = createFunction(addr, name);
        println("seeded " + (f == null ? "null" : f.getName()) + " at " + addr);
    }
}
