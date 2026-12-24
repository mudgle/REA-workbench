import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.scalar.Scalar;
import ghidra.program.model.address.*;
public class FindWrites extends GhidraScript {
  public void run() throws Exception {
    long[] want = {0x140L, 0x13cL, 0x144L};
    for (Function f : currentProgram.getFunctionManager().getFunctions(true)) {
      InstructionIterator it = currentProgram.getListing().getInstructions(f.getBody(), true);
      while (it.hasNext()) {
        Instruction i = it.next();
        String mn = i.getMnemonicString();
        if (!mn.startsWith("MOV") && !mn.startsWith("LEA")) continue;
        boolean hit=false;
        for (int op=0; op<i.getNumOperands(); op++) {
          for (Object o : i.getOpObjects(op)) if (o instanceof Scalar) {
            long v=((Scalar)o).getUnsignedValue();
            for (long w: want) if (v==w) hit=true;
          }
        }
        if (hit) println(f.getName()+" "+i.getAddress()+"  "+i.toString());
      }
    }
  }
}
