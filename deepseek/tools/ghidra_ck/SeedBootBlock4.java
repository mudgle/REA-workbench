import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;

public class SeedBootBlock4 extends GhidraScript {
    @Override
    public void run() throws Exception {
        seed(0xFC874L, "flash_boot_block_func6");
        seed(0xFC8B6L, "flash_boot_block_func7");
        seed(0xFC926L, "flash_boot_block_func8");
        seed(0xFC958L, "flash_boot_block_func9");
        seed(0xFC95AL, "flash_boot_block_func10");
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
