// Find instructions that use selected immediate constants as operands.
// Usage: -postScript FindConst.java "0x417,0x65,0x4F4" [maxHits]
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.scalar.Scalar;
import ghidra.program.model.address.*;
import java.util.*;

public class FindConst extends GhidraScript {
    public void run() throws Exception {
        String[] args = getScriptArgs();
        Set<Long> targets = new LinkedHashSet<>();
        int maxHits = 1000;
        for (String arg : args) {
            for (String s : arg.split(",")) {
                s = s.trim();
                if (s.isEmpty()) continue;
                if (s.startsWith("0x") || s.startsWith("0X")) targets.add(Long.parseLong(s.substring(2), 16));
                else if (s.matches("[0-9]+")) targets.add(Long.parseLong(s));
                else { /* ignore non-numeric tokens such as max=N */ }
            }
        }
        println("TARGETS " + targets);
        Listing listing = currentProgram.getListing();
        FunctionManager fm = currentProgram.getFunctionManager();
        int hits = 0;
        for (Function f : fm.getFunctions(true)) {
            for (Instruction ins : listing.getInstructions(f.getBody(), true)) {
                for (int i = 0; i < ins.getNumOperands(); i++) {
                    Object[] objs = ins.getOpObjects(i);
                    for (Object o : objs) {
                        if (o instanceof Scalar) {
                            long v = ((Scalar) o).getUnsignedValue();
                            if (targets.contains(v)) {
                                println(String.format("HIT %08x %s | %s | func=%s", ins.getAddress().getOffset(),
                                        v == 0x10 ? "" : "0x" + Long.toHexString(v),
                                        ins.toString(), f.getName() + "@" + f.getEntryPoint()));
                                hits++;
                                if (hits >= maxHits) { println("MAXHITS"); return; }
                            }
                        }
                    }
                }
            }
        }
        println("TOTALHITS " + hits);
    }
}
