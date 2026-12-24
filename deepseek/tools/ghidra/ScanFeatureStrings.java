
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.mem.*;
import java.nio.charset.StandardCharsets;
public class ScanFeatureStrings extends GhidraScript {
  public void run() throws Exception {
    String[] terms = {"Live data","Injected quantity","eoi_soi","antilag timing and fuel hooks","tokens unlock multimap","IQ limit smoke","Boost taper window","K-line"};
    Memory mem = currentProgram.getMemory();
    Address min = currentProgram.getMinAddress();
    Address max = currentProgram.getMaxAddress();
    for (String t : terms) {
      byte[] pat = t.getBytes(StandardCharsets.US_ASCII);
      int count = 0;
      Address a = min;
      while (true) {
        Address found = mem.findBytes(a, pat, null, true, monitor);
        if (found == null) break;
        if (count < 6) println(t+" @ "+found);
        count++;
        Address next = found.add(pat.length);
        if (next.compareTo(found) <= 0) break;
        a = next;
      }
      println("COUNT "+t+" = "+count);
    }
  }
}
