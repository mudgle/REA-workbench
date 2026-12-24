
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import java.io.*;
public class DecompFunc extends GhidraScript {
  public void run() throws Exception {
    String[] a = getScriptArgs();
    PrintWriter out = new PrintWriter(new FileWriter(a[0]));
    DecompInterface ifc = new DecompInterface();
    ifc.openProgram(currentProgram);
    for (int i=1;i<a.length;i++) {
      long v = Long.parseLong(a[i].replace("0x","").replace("0X",""),16);
      Address addr = toAddr(v);
      out.println("== "+addr);
      Function f = currentProgram.getFunctionManager().getFunctionAt(addr);
      if (f==null) {
        disassemble(addr);
        f = createFunction(addr, null);
        if (f!=null) println("created function "+f.getEntryPoint());
      }
      if (f==null) { out.println("not found"); continue; }
      out.println("func "+f.getEntryPoint()+" size bytes");
      DecompileResults res = ifc.decompileFunction(f, 120, monitor);
      if (res!=null && res.decompileCompleted()) out.println(res.getDecompiledFunction().getC());
      else out.println("decompile failed "+res.getErrorMessage());
    }
    out.close();
  }
}
