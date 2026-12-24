import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
public class FindCalls extends GhidraScript {
  public void run() throws Exception {
    long v = Long.parseLong(getScriptArgs()[0].replace("0x",""),16);
    var target = toAddr(v);
    ReferenceIterator it = currentProgram.getReferenceManager().getReferencesTo(target);
    while (it.hasNext()) {
      Reference r = it.next();
      if (!r.getReferenceType().isCall()) continue;
      Function f = currentProgram.getFunctionManager().getFunctionContaining(r.getFromAddress());
      println((f==null?"?":f.getName()) + " at " + r.getFromAddress());
    }
  }
}
