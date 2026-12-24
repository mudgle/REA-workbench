// Show references to given addresses (VA or RVA hex). Prints referencing instruction and containing function.
// Optional argument "decomp" causes referencing functions to be decompiled.
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import ghidra.program.model.symbol.*;
import java.util.*;

public class XrefAt extends GhidraScript {
    public void run() throws Exception {
        DecompInterface di = new DecompInterface();
        di.openProgram(currentProgram);
        boolean decomp = false;
        for (String s : getScriptArgs()) if (s.equals("decomp")) decomp = true;
        for (String s : getScriptArgs()) {
            if (s.equals("decomp")) continue;
            String a = s.trim();
            if (a.startsWith("0x") || a.startsWith("0X")) a = a.substring(2);
            long off = Long.parseLong(a, 16);
            Address addr = toAddr(off);
            println("===== REFS TO " + addr + " =====");
            ReferenceIterator refs = currentProgram.getReferenceManager().getReferencesTo(addr);
            Set<Function> funcs = new LinkedHashSet<>();
            for (Reference r : refs) {
                Address from = r.getFromAddress();
                Function cf = getFunctionContaining(from);
                Instruction ins = getInstructionAt(from);
                println("  from " + from + " type=" + r.getReferenceType() + " func=" + (cf != null ? cf.getName() + "@" + cf.getEntryPoint() : "?") + " ins=" + (ins != null ? ins.toString() : "?"));
                if (cf != null) funcs.add(cf);
            }
            if (decomp) {
                for (Function f : funcs) {
                    println("----- DECOMP " + f.getName() + " @ " + f.getEntryPoint() + " -----");
                    DecompileResults res = di.decompileFunction(f, 90, monitor);
                    if (res != null && res.decompileCompleted()) println(res.getDecompiledFunction().getC());
                    else println("DECOMP FAIL " + (res != null ? res.getErrorMessage() : "null"));
                }
            }
        }
    }
}
