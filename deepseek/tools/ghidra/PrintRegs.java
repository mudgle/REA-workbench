
import ghidra.app.script.GhidraScript;
import ghidra.program.model.lang.*;
import java.util.List;
public class PrintRegs extends GhidraScript {
  public void run() throws Exception {
    List<Register> rs = currentProgram.getLanguage().getRegisters();
    int n=0;
    for (Register r : rs) {
      String nm = r.getName().toLowerCase();
      if (nm.contains("dpp") || nm.startsWith("ext")) {
        println("REG "+r.getName()+" size="+r.getBitLength());
        n++;
      }
    }
    println("matched "+n+" of "+rs.size());
  }
}
