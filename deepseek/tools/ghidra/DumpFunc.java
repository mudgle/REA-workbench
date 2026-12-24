import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import java.io.*;
public class DumpFunc extends GhidraScript {
  public void run() throws Exception {
    String[] a = getScriptArgs();
    PrintWriter w = new PrintWriter(new FileWriter(a[0]));
    long v = Long.parseLong(a[1].replace("0x","").replace("0X",""),16);
    Function f = currentProgram.getFunctionManager().getFunctionAt(toAddr(v));
    if (f == null) { w.println("not found"); w.close(); return; }
    w.println("== " + f.getName() + " " + f.getEntryPoint());
    InstructionIterator it = currentProgram.getListing().getInstructions(f.getBody(), true);
    while (it.hasNext()) {
      Instruction i = it.next();
      StringBuilder sb = new StringBuilder();
      sb.append(i.getAddress()).append("  ");
      byte[] bytes = i.getBytes();
      for (int k=0;k<bytes.length;k++) sb.append(String.format("%02x ", bytes[k]));
      sb.append("  ").append(i.toString());
      w.println(sb.toString());
    }
    w.close();
    println("wrote " + a[0]);
  }
}
