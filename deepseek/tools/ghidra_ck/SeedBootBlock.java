import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.Instruction;

/** Seed the flash boot-block code at CPU 0xFC000 (file 0x7C000). */
public class SeedBootBlock extends GhidraScript {
    @Override
    public void run() throws Exception {
        Address a = toAddr(0xFC000L);
        if (getFunctionAt(a) == null) {
            disassemble(a);
            Instruction ins = getInstructionAt(a);
            if (ins != null) {
                Function f = createFunction(a, "flash_boot_block_entry");
                println("seeded " + (f == null ? "null" : f.getName()) + " at " + a);
            } else {
                println("no instruction at " + a);
            }
        } else {
            println("function already present at " + a);
        }
        println("functions=" + currentProgram.getFunctionManager().getFunctionCount());
    }
}
