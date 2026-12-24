
import ghidra.app.script.GhidraScript;
import ghidra.app.services.Analyzer;
import ghidra.app.plugin.core.analysis.AutoAnalysisManager;
public class DisableAnalyzers extends GhidraScript {
  public void run() throws Exception {
    AutoAnalysisManager am = AutoAnalysisManager.getAnalysisManager(currentProgram);
    for (Analyzer a : am.getAnalyzers()) {
      String n = a.getName();
      if (n.equals("Address Table") || n.contains("Decompiler Parameter ID") || n.contains("Stack")) {
        a.setDefaultEnablement(false);
        println("disabled "+n);
      }
    }
    println("pre-script done");
  }
}
