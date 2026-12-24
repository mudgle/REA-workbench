
import ghidra.app.script.GhidraScript;
public class EmuCheck extends GhidraScript {
  public void run() throws Exception {
    try {
      Object proc = currentProgram.getLanguage().getProcessor();
      java.lang.reflect.Method m = proc.getClass().getMethod("getEmulate");
      Object em = m.invoke(proc);
      println("processor="+proc.getClass().getName()+" emulate="+em);
    } catch (Throwable t) {
      println("no emulator: "+t);
    }
  }
}
