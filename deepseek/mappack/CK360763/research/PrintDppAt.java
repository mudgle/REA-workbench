import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.lang.Register;

public class PrintDppAt extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        Register[] regs = { currentProgram.getRegister("DPP0"), currentProgram.getRegister("DPP1"),
                            currentProgram.getRegister("DPP2"), currentProgram.getRegister("DPP3") };
        for (String s : args) {
            long v = Long.parseLong(s.replace("0x",""), 16);
            Address a = toAddr(v);
            StringBuilder sb = new StringBuilder();
            sb.append("ADDR ").append(a);
            for (Register r : regs) {
                ghidra.program.model.lang.RegisterValue rv = currentProgram.getProgramContext().getRegisterValue(r, a);
                java.math.BigInteger val = (rv == null) ? null : rv.getUnsignedValue();
                sb.append(' ').append(r.getName()).append('=').append(val == null ? "null" : ("0x" + val.toString(16)));
            }
            println(sb.toString());
        }
    }
}
