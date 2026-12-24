
import ghidra.app.script.GhidraScript;
import ghidra.program.model.lang.*;
import ghidra.program.model.address.*;
import ghidra.program.model.symbol.*;
public class SetDpp extends GhidraScript {
  public void run() throws Exception {
    Register d0 = currentProgram.getRegister("DPP0");
    Address a = toAddr(0x483EAL);
    Address b = toAddr(0x48410L);
    currentProgram.getProgramContext().setValue(d0, a, b, java.math.BigInteger.valueOf(0x33));
    disassemble(a);
    println("dpp0 at "+a+" = "+currentProgram.getProgramContext().getRegisterValue(d0,a));
    Address tgt = toAddr(0xCC682L);
    for (Reference r : currentProgram.getReferenceManager().getReferencesTo(tgt)) {
      println("REF from "+r.getFromAddress()+" type "+r.getReferenceType());
    }
    println("done");
  }
}
