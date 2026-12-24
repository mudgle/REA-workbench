import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.mem.*;

public class GhidraInfo extends GhidraScript {
    public void run() throws Exception {
        println("PROGRAM " + currentProgram.getName());
        println("LANGUAGE " + currentProgram.getLanguageID());
        println("COMPILER " + currentProgram.getCompilerSpec().getCompilerSpecID());
        println("IMAGE_BASE " + currentProgram.getImageBase());
        println("FUNCTIONS " + currentProgram.getFunctionManager().getFunctionCount());
        println("INSTRUCTIONS " + currentProgram.getListing().getNumInstructions());
        println("DEFINED_DATA " + currentProgram.getListing().getNumDefinedData());
        println("SYMBOLS " + currentProgram.getSymbolTable().getNumSymbols());
        for (MemoryBlock b : currentProgram.getMemory().getBlocks()) {
            println("BLOCK " + b.getName() + " " + b.getStart() + "-" + b.getEnd()
                + " size=0x" + Long.toHexString(b.getSize())
                + " init=" + b.isInitialized() + " exec=" + b.isExecute());
        }
    }
}
