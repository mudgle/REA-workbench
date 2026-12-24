// Decompile the function(s) containing the given addresses, and print callers/references.
// Usage: -postScript Decomp.java 0x4ec32c 0x4ec440 ...
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import ghidra.program.model.symbol.*;
import java.util.*;

public class Decomp extends GhidraScript {
    public void run() throws Exception {
        DecompInterface di = new DecompInterface();
        di.toggleCCode(true);
        di.toggleSyntaxTree(true);
        di.openProgram(currentProgram);
        for (String s : getScriptArgs()) {
            String a = s.trim();
            if (a.isEmpty()) continue;
            if (a.startsWith("0x") || a.startsWith("0X")) a = a.substring(2);
            long off = Long.parseLong(a, 16);
            Address addr = toAddr(off);
            Function f = getFunctionContaining(addr);
            if (f == null) { println("NO FUNCTION AT " + s); continue; }
            println("===== FUNC " + f.getName() + " @ " + f.getEntryPoint() + " =====");
            println("CALLERS:");
            ReferenceIterator refs = currentProgram.getReferenceManager().getReferencesTo(f.getEntryPoint());
            for (Reference r : refs) {
                Function cf = getFunctionContaining(r.getFromAddress());
                println("  from " + r.getFromAddress() + " (" + (cf != null ? cf.getName() : "?") + ") type=" + r.getReferenceType());
            }
            DecompileResults res = di.decompileFunction(f, 90, monitor);
            if (res != null && res.decompileCompleted()) {
                println(res.getDecompiledFunction().getC());
            } else if (res != null) {
                println("DECOMP FAIL: " + res.getErrorMessage());
            }
        }
    }
}
