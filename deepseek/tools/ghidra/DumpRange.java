import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.*;
import java.io.*;
public class DumpRange extends GhidraScript {
  public void run() throws Exception {
    String[] a=getScriptArgs();
    PrintWriter w=new PrintWriter(new FileWriter(a[0]));
    long from=Long.parseLong(a[1].replace("0x",""),16);
    long to=Long.parseLong(a[2].replace("0x",""),16);
    Address s=toAddr(from), e=toAddr(to);
    Address p=s;
    while(p.compareTo(e)<=0){
      Instruction ins=currentProgram.getListing().getInstructionAt(p);
      if(ins==null){ disassemble(p); ins=currentProgram.getListing().getInstructionAt(p); }
      if(ins==null){ w.println(p+"  ?? "+String.format("%02x", currentProgram.getMemory().getByte(p)&0xFF)); p=p.add(1); continue; }
      byte[] bs=ins.getBytes();
      StringBuilder sb=new StringBuilder();
      sb.append(ins.getAddress()).append("  ");
      for(byte x:bs) sb.append(String.format("%02x ",x));
      sb.append("  ").append(ins.toString());
      w.println(sb);
      p=ins.getMaxAddress().add(1);
    }
    w.close();
    println("done "+a[0]);
  }
}
