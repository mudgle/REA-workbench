
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.symbol.Reference;
import ghidra.program.model.symbol.ReferenceManager;
public class FindRefsTo extends GhidraScript {
  public void run() throws Exception {
    String[] a = getScriptArgs();
    for (String s : a) {
      long v = Long.parseLong(s.replace("0x","").replace("0X",""),16);
      Address addr = toAddr(v);
      ReferenceManager rm = currentProgram.getReferenceManager();
      println("REFS to "+addr);
      for (Reference r : rm.getReferencesTo(addr)) {
        println("  from "+r.getFromAddress()+" type "+r.getReferenceType());
      }
    }
  }
}
