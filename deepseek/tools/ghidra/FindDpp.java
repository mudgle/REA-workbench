
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
public class FindDpp extends GhidraScript {
  public void run() throws Exception {
    Listing lst = currentProgram.getListing();
    InstructionIterator it = lst.getInstructions(true);
    int n=0;
    while (it.hasNext() && n<400) {
      Instruction ins = it.next();
      String s = ins.toString();
      if (s.toLowerCase().contains("dpp")) { println(ins.getAddress()+"  "+s); n++; }
    }
    println("done");
  }
}
