import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import java.io.*;

public class DumpAll extends GhidraScript {
    public void run() throws Exception {
        String[] a = getScriptArgs();
        PrintWriter w = new PrintWriter(new FileWriter(a[0]));
        FunctionManager fm = currentProgram.getFunctionManager();
        w.println("; functions: " + fm.getFunctionCount());
        FunctionIterator fit = fm.getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            w.println("; FUNC " + f.getEntryPoint() + " " + f.getName() + " size=" + f.getBody().getNumAddresses());
        }
        w.println("; ===== disassembly =====");
        InstructionIterator it = currentProgram.getListing().getInstructions(true);
        while (it.hasNext()) {
            Instruction ins = it.next();
            StringBuilder sb = new StringBuilder();
            sb.append(String.format("%08X  ", ins.getAddress().getOffset()));
            byte[] b = ins.getBytes();
            for (byte x : b) sb.append(String.format("%02X ", x & 0xff));
            while (sb.length() < 34) sb.append(' ');
            sb.append(ins.getMnemonicString());
            int n = ins.getNumOperands();
            if (n > 0) sb.append(' ');
            for (int k = 0; k < n; k++) {
                if (k > 0) sb.append(',');
                sb.append(ins.getDefaultOperandRepresentation(k));
            }
            w.println(sb.toString());
        }
        w.close();
        println("done");
    }
}