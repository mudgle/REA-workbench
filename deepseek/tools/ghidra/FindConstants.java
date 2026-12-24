import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.*;
import ghidra.program.model.address.*;
import ghidra.program.model.scalar.Scalar;
import java.io.*;
import java.util.*;
public class FindConstants extends GhidraScript {
  public void run() throws Exception {
    long[] want = { 0x1C0000L, 0x1FE000L, 0x180000L, 0x2554L, 0x8631L, 0xEFCDL, 0x10000L };
    Set<String> seen = new HashSet<>();
    for (Function f : currentProgram.getFunctionManager().getFunctions(true)) {
      InstructionIterator it = currentProgram.getListing().getInstructions(f.getBody(), true);
      while (it.hasNext()) {
        Instruction ins = it.next();
        for (int i = 0; i < ins.getNumOperands(); i++) {
          for (Object o : ins.getOpObjects(i)) {
            if (o instanceof Scalar) {
              long v = ((Scalar) o).getUnsignedValue();
              for (long w : want) {
                if (v == w) {
                  String key = f.getName() + ":" + Long.toHexString(w);
                  if (seen.add(key)) println(f.getEntryPoint() + " " + f.getName() + " uses 0x" + Long.toHexString(w) + " at " + ins.getAddress());
                }
              }
            }
          }
        }
      }
    }
  }
}
