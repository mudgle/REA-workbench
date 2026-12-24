
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.*;
import java.io.*;
public class DecompileCreate extends GhidraScript {
  public void run() throws Exception {
    String[] a = getScriptArgs();
    PrintWriter out = new PrintWriter(new FileWriter(a[0]));
    DecompInterface ifc = new DecompInterface();
    ifc.openProgram(currentProgram);
    for (int i = 1; i < a.length; i++) {
      String[] kv = a[i].split(":");
      long v = Long.parseLong(kv[1].replace("0x",""),16);
      Address addr = toAddr(v);
      Function f = currentProgram.getFunctionManager().getFunctionContaining(addr);
      if (f == null) {
        disassemble(addr);
        f = createFunction(addr, kv[0]);
      }
      out.println("== "+kv[0]+" at "+addr+" func="+f);
      if (f == null) continue;
      DecompileResults res = ifc.decompileFunction(f, 120, monitor);
      if (res != null && res.decompileCompleted()) out.println(res.getDecompiledFunction().getC());
      else out.println("decompile failed");
    }
    out.close();
  }
}
