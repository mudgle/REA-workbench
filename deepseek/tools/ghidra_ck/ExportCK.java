import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Data;
import ghidra.program.model.listing.DataIterator;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import ghidra.program.model.mem.MemoryBlock;
import ghidra.program.model.symbol.Reference;
import ghidra.program.model.symbol.SourceType;
import ghidra.program.model.symbol.Symbol;
import ghidra.program.model.symbol.SymbolIterator;
import java.io.BufferedWriter;
import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;
import java.util.TreeMap;
import java.util.TreeSet;

public class ExportCK extends GhidraScript {
    private PrintWriter out;

    @Override
    public void run() throws Exception {
        String dir = getScriptArgs().length > 0 ? getScriptArgs()[0] : "C:\\REA\\deepseek\\mappack\\CK360763\\ghidra\\exports";
        File d = new File(dir);
        if (!d.exists()) d.mkdirs();
        println("Exporting to " + dir);

        exportBlocks(dir);
        exportFunctions(dir);
        exportSymbols(dir);
        exportInstructions(dir);
        exportReferences(dir);
        exportData(dir);
        exportStrings(dir);
        exportCoverage(dir);
        println("Export complete");
    }

    private PrintWriter open(String path) throws Exception {
        return new PrintWriter(new BufferedWriter(new OutputStreamWriter(new FileOutputStream(path), StandardCharsets.UTF_8)));
    }

    private String esc(String s) {
        if (s == null) return "";
        return "\"" + s.replace("\"", "\"\"") + "\"";
    }

    private long size(Function f) {
        return f.getBody().getNumAddresses();
    }

    private void exportBlocks(String dir) throws Exception {
        out = open(new File(dir, "memory_blocks.csv").getPath());
        out.println("name,start,end,size_hex,initialized,executable,read,write,volatile");
        for (MemoryBlock b : currentProgram.getMemory().getBlocks()) {
            out.println(String.join(",",
                esc(b.getName()), esc(b.getStart().toString()), esc(b.getEnd().toString()),
                esc("0x" + Long.toHexString(b.getSize())),
                "" + b.isInitialized(), "" + b.isExecute(), "" + b.isRead(), "" + b.isWrite(), "" + b.isVolatile()));
        }
        out.close();
    }

    private void exportFunctions(String dir) throws Exception {
        out = open(new File(dir, "functions.csv").getPath());
        out.println("entry,name,namespace,size_bytes,body_min,body_max,calling_convention,is_thunk,is_external,signature");
        FunctionIterator it = currentProgram.getFunctionManager().getFunctions(true);
        int n = 0;
        while (it.hasNext()) {
            Function f = it.next();
            n++;
            Address e = f.getEntryPoint();
            String sig = "";
            try { sig = f.getPrototypeString(false, false); } catch (Exception ignore) {}
            out.println(String.join(",",
                esc(e.toString()), esc(f.getName()), esc(f.getParentNamespace().getName()),
                "" + size(f), esc(f.getBody().getMinAddress().toString()), esc(f.getBody().getMaxAddress().toString()),
                esc(f.getCallingConventionName()), "" + f.isThunk(), "" + f.isExternal(), esc(sig)));
        }
        out.close();
        println("functions=" + n);
    }

    private void exportSymbols(String dir) throws Exception {
        out = open(new File(dir, "symbols.csv").getPath());
        out.println("address,name,type,namespace,source,primary,external");
        SymbolIterator it = currentProgram.getSymbolTable().getAllSymbols(true);
        int n = 0;
        while (it.hasNext()) {
            Symbol s = it.next();
            n++;
            Address a = s.getAddress();
            out.println(String.join(",",
                esc(a == null ? "" : a.toString()), esc(s.getName()), esc(s.getSymbolType().toString()),
                esc(s.getParentNamespace().getName()), esc(s.getSource().toString()),
                "" + s.isPrimary(), "" + s.isExternal()));
        }
        out.close();
        println("symbols=" + n);
    }

    private Map<Address, String> functionNames() {
        Map<Address, String> m = new HashMap<>();
        FunctionIterator fit = currentProgram.getFunctionManager().getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            m.put(f.getEntryPoint(), f.getName());
        }
        return m;
    }

    private void exportInstructions(String dir) throws Exception {
        out = open(new File(dir, "disassembly.txt").getPath());
        Map<Address, String> fnames = functionNames();
        InstructionIterator it = currentProgram.getListing().getInstructions(true);
        int n = 0;
        while (it.hasNext()) {
            Instruction ins = it.next();
            Address a = ins.getAddress();
            String fn = fnames.get(a);
            if (fn != null) {
                out.println();
                out.println("; ===== function " + fn + " @ " + a + " =====");
            }
            StringBuilder sb = new StringBuilder();
            sb.append(String.format("%06X  ", a.getOffset()));
            for (byte b : ins.getBytes()) sb.append(String.format("%02X ", b & 0xFF));
            while (sb.length() < 30) sb.append(' ');
            sb.append(ins.getMnemonicString());
            int no = ins.getNumOperands();
            if (no > 0) sb.append(' ');
            for (int k = 0; k < no; k++) {
                if (k > 0) sb.append(',');
                sb.append(ins.getDefaultOperandRepresentation(k));
            }
            out.println(sb.toString());
            n++;
        }
        out.close();
        println("instructions=" + n);
    }

    private void exportReferences(String dir) throws Exception {
        out = open(new File(dir, "references.csv").getPath());
        out.println("from,to,type,source,instruction");
        InstructionIterator it = currentProgram.getListing().getInstructions(true);
        int n = 0;
        while (it.hasNext()) {
            Instruction ins = it.next();
            for (Reference r : ins.getReferencesFrom()) {
                Address to = r.getToAddress();
                out.println(String.join(",",
                    esc(ins.getAddress().toString()), esc(to == null ? "" : to.toString()),
                    esc(r.getReferenceType().toString()), esc(r.getSource().toString()), esc(ins.toString())));
                n++;
            }
        }
        out.close();
        println("references=" + n);
    }

    private void exportData(String dir) throws Exception {
        out = open(new File(dir, "defined_data.csv").getPath());
        out.println("address,type,length,value");
        DataIterator it = currentProgram.getListing().getDefinedData(true);
        int n = 0;
        while (it.hasNext()) {
            Data data = it.next();
            n++;
            String value = "";
            try {
                if (data.getLength() <= 32) value = data.getDefaultValueRepresentation();
            } catch (Exception ignore) {}
            out.println(String.join(",",
                esc(data.getAddress().toString()), esc(data.getDataType().getName()),
                "" + data.getLength(), esc(value)));
        }
        out.close();
        println("defined_data=" + n);
    }

    private void exportStrings(String dir) throws Exception {
        out = open(new File(dir, "strings.txt").getPath());
        int n = 0;
        for (MemoryBlock b : currentProgram.getMemory().getBlocks()) {
            if (!b.isInitialized()) continue;
            long len = b.getSize();
            if (len > 0x200000) continue;
            int start = -1;
            for (int i = 0; i <= (int) len; i++) {
                int bv = -1;
                if (i < (int) len) {
                    try { bv = currentProgram.getMemory().getByte(b.getStart().add(i)) & 0xFF; }
                    catch (Exception e) { bv = -1; }
                }
                boolean printable = bv >= 0x20 && bv <= 0x7E;
                if (printable) {
                    if (start < 0) start = i;
                } else if (start >= 0) {
                    int L = i - start;
                    if (L >= 4) {
                        StringBuilder s = new StringBuilder();
                        for (int j = start; j < i; j++) {
                            try { s.append((char) (currentProgram.getMemory().getByte(b.getStart().add(j)) & 0xFF)); }
                            catch (Exception ignore) {}
                        }
                        out.println(String.format("%06X  len=%d  %s", b.getStart().getOffset() + start, L, s.toString()));
                        n++;
                    }
                    start = -1;
                }
            }
        }
        out.close();
        println("strings=" + n);
    }

    private void exportCoverage(String dir) throws Exception {
        TreeMap<Long, Integer> insCounts = new TreeMap<>();
        TreeMap<Long, Integer> funcCounts = new TreeMap<>();
        TreeSet<Long> pages = new TreeSet<>();
        InstructionIterator it = currentProgram.getListing().getInstructions(true);
        while (it.hasNext()) {
            Instruction ins = it.next();
            long page = (ins.getAddress().getOffset() / 0x1000L) * 0x1000L;
            insCounts.put(page, insCounts.getOrDefault(page, 0) + 1);
            pages.add(page);
        }
        FunctionIterator fit = currentProgram.getFunctionManager().getFunctions(true);
        while (fit.hasNext()) {
            Function f = fit.next();
            long page = (f.getEntryPoint().getOffset() / 0x1000L) * 0x1000L;
            funcCounts.put(page, funcCounts.getOrDefault(page, 0) + 1);
            pages.add(page);
        }
        out = open(new File(dir, "coverage.csv").getPath());
        out.println("page_start,instructions,functions");
        for (Long p : pages) {
            out.println(String.format("0x%06X,%d,%d", p, insCounts.getOrDefault(p, 0), funcCounts.getOrDefault(p, 0)));
        }
        out.close();
        println("coverage_pages=" + pages.size());
    }
}
