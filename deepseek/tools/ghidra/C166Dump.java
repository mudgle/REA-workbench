import ghidra.app.script.GhidraScript;
import ghidra.app.cmd.disassemble.DisassembleCommand;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import java.io.*;

public class C166Dump extends GhidraScript {
    public void run() throws Exception {
        String[] a = getScriptArgs();
        PrintWriter w = new PrintWriter(new FileWriter(a[0]));
        for (int i = 1; i < a.length; i++) {
            String[] se = a[i].split("-");
            long s = Long.parseLong(se[0].replace("0x",""), 16);
            long e = Long.parseLong(se[1].replace("0x",""), 16);
            Address sa = toAddr(s), ea = toAddr(e);
            AddressSet set = new AddressSet(sa, ea);
            DisassembleCommand cmd = new DisassembleCommand(sa, set, true);
            cmd.applyTo(currentProgram, monitor);
            w.println("; ===== range " + Long.toHexString(s) + "-" + Long.toHexString(e) + " =====");
            InstructionIterator it = currentProgram.getListing().getInstructions(set, true);
            while (it.hasNext()) {
                Instruction ins = it.next();
                StringBuilder sb = new StringBuilder();
                sb.append(String.format("%06X  ", ins.getAddress().getOffset()));
                byte[] b = ins.getBytes();
                for (byte x : b) sb.append(String.format("%02X ", x & 0xff));
                while (sb.length() < 32) sb.append(' ');
                sb.append(ins.getMnemonicString());
                int n = ins.getNumOperands();
                if (n > 0) sb.append(' ');
                for (int k = 0; k < n; k++) {
                    if (k > 0) sb.append(',');
                    sb.append(ins.getDefaultOperandRepresentation(k));
                }
                w.println(sb.toString());
            }
        }
        w.close();
        println("done");
    }
}