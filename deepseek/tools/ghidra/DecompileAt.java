import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.*;
import java.io.*;
public class DecompileAt extends GhidraScript {
    public void run() throws Exception {
        String[] args = getScriptArgs();
        PrintWriter out = new PrintWriter(new FileWriter(args[0]));
        DecompInterface ifc = new DecompInterface();
        ifc.openProgram(currentProgram);
        for (int i = 1; i < args.length; i++) {
            String[] kv = args[i].split(":");
            String label = kv[0];
            Function f = null;
            if (kv.length == 2) {
                long v = Long.parseLong(kv[1].replace("0x", "").replace("0X", ""), 16);
                Address a = toAddr(v);
                f = currentProgram.getFunctionManager().getFunctionAt(a);
                if (f == null) f = currentProgram.getFunctionManager().getFunctionContaining(a);
                out.println("addr " + a + " inMemory=" + currentProgram.getMemory().contains(a));
            }
            out.println("== " + label);
            if (f == null) { out.println("not found"); continue; }
            out.println("func " + f.getEntryPoint() + " " + f.getName());
            DecompileResults res = ifc.decompileFunction(f, 90, monitor);
            if (res != null && res.decompileCompleted()) out.println(res.getDecompiledFunction().getC());
            else out.println("decompile failed");
        }
        out.close();
    }
}