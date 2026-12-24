import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.Instruction;

public class SeedBootBlock2 extends GhidraScript {
    @Override
    public void run() throws Exception {
        seed(0xFC0D2L, "flash_boot_block_func2");
        println("functions=" + currentProgram.getFunctionManager().getFunctionCount());
    }

    private void seed(long a, String name) throws Exception {
        Address addr = toAddr(a);
        if (getFunctionAt(addr) != null) {
            println("already " + addr);
            return;
        }
        disassemble(addr);
        Instruction ins = getInstructionAt(addr);
        if (ins == null) {
            println("no instruction " + addr);
            return;
        }
        Function f = createFunction(addr, name);
        println("seeded " + (f == null ? "null" : f.getName()) + " at " + addr);
    }
}
