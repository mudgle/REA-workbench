
import ghidra.app.script.GhidraScript;
import ghidra.app.services.Analyzer;
import ghidra.app.plugin.core.analysis.AutoAnalysisManager;
public class AnalyzeNoAddrTable extends GhidraScript {
  public void run() throws Exception {
    AutoAnalysisManager am = AutoAnalysisManager.getAnalysisManager(currentProgram);
    for (Analyzer a : am.getAnalyzers()) {
      String n = a.getName();
      if (n.contains("Address Table") || n.contains("Decompiler Parameter") || n.contains("Stack") || n.contains("Aggressive")) {
        a.setDefaultEnablement(false);
        println("disabled "+n);
      }
    }
    am.startAnalysis(monitor);
    println("analysis finished");
  }
}
