// Rebuild the single-file, hostable app from source.
// Reads edc15p-tuner.src.html, inlines each referenced .js, writes index.html.
//   node build.js
const fs = require("fs"), path = require("path");
const dir = __dirname;
const SRC = "edc15p-tuner.src.html", OUT = "index.html";
let html = fs.readFileSync(path.join(dir, SRC), "utf8");
let missing = [], inlined = [];
html = html.replace(/<script src="([^"]+)"><\/script>/g, (m, src) => {
  const p = path.join(dir, src);
  if (!fs.existsSync(p)) { missing.push(src); return m; }
  inlined.push(src);
  const code = fs.readFileSync(p, "utf8").replace(/<\/script>/gi, "<\\/script>");
  return `<script>\n/* inlined: ${src} */\n${code}\n</script>`;
});
if (missing.length) { console.error("MISSING:", missing.join(", ")); process.exit(1); }
fs.writeFileSync(path.join(dir, OUT), html);
console.log("inlined:", inlined.join(", "));
console.log("wrote", OUT, fs.statSync(path.join(dir, OUT)).size, "bytes");
