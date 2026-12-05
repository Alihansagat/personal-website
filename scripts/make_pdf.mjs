// Render Markdown files (with ```mermaid blocks and ![](x.svg|png) images) into one PDF.
// Usage: node scripts/make_pdf.mjs "Title" out.pdf file1.md file2.md ...
// Dev-only; uses tests/node_modules (marked, mermaid, puppeteer-core) and local Chrome.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const req = createRequire(path.join(root, "tests", "package.json"));
const { marked } = req("marked");
const puppeteer = (await import(pathToFileURL(req.resolve("puppeteer-core")).href)).default;
const mermaidJs = fs.readFileSync(req.resolve("mermaid/dist/mermaid.min.js"), "utf8");

const [title, out, ...files] = process.argv.slice(2);
const renderer = new marked.Renderer();
const origCode = renderer.code.bind(renderer);
renderer.code = (tok) => tok.lang === "mermaid" ? `<pre class="mermaid">${tok.text.replace(/</g, "&lt;")}</pre>` : origCode(tok);

let body = "";
for (const f of files) {
  const dir = path.dirname(path.resolve(f));
  let md = fs.readFileSync(f, "utf8");
  // Inline mermaid source files referenced as  <!-- mermaid: path -->
  md = md.replace(/<!-- mermaid: (.+?) -->/g, (_, p) => "```mermaid\n" + fs.readFileSync(path.resolve(dir, p), "utf8") + "\n```");
  let html = marked.parse(md, { renderer, gfm: true });
  // Inline local images as data URIs
  html = html.replace(/<img src="([^"]+)" alt="([^"]*)"/g, (m, src, alt) => {
    if (/^https?:/.test(src)) return m;
    const p = path.resolve(dir, src);
    if (!fs.existsSync(p)) return m;
    const ext = path.extname(p).slice(1).replace("svg", "svg+xml").replace("jpg", "jpeg");
    return `<img src="data:image/${ext};base64,${fs.readFileSync(p).toString("base64")}" alt="${alt}"`;
  });
  body += `<section class="doc">${html}</section>`;
}

const page = `<!doctype html><html><head><meta charset="utf-8"><title>${title}</title><style>
  @page { size: A4; margin: 16mm 14mm 18mm; }
  body { font: 10.5pt/1.5 -apple-system, "Helvetica Neue", Arial, sans-serif; color: #1b1b1f; }
  h1 { font-size: 20pt; border-bottom: 2px solid #5b5bd6; padding-bottom: 4px; margin-top: 0; }
  h2 { font-size: 14pt; color: #3a3a9e; margin-top: 18px; }
  h3 { font-size: 12pt; }
  .doc { page-break-after: always; }
  .doc:last-child { page-break-after: auto; }
  table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9pt; page-break-inside: auto; }
  tr { page-break-inside: avoid; }
  th, td { border: 1px solid #c9c9d6; padding: 4px 6px; vertical-align: top; text-align: left; }
  th { background: #eeeef8; }
  code { font: 8.8pt Menlo, monospace; background: #f3f3f7; padding: 0 3px; border-radius: 3px; }
  pre { background: #f6f6fa; padding: 8px; border-radius: 6px; white-space: pre-wrap; word-break: break-word; font-size: 8.5pt; }
  pre code { background: none; padding: 0; }
  pre.mermaid { background: #fff; text-align: center; page-break-inside: avoid; }
  img { max-width: 100%; page-break-inside: avoid; }
  img.shot { border: 1px solid #ccc; }
  blockquote { border-left: 3px solid #5b5bd6; margin: 6px 0; padding: 2px 10px; color: #444; background: #f7f7fc; }
  .cover { text-align: center; padding-top: 220px; }
</style></head><body>${body}
<script>${mermaidJs}</script>
<script>mermaid.initialize({ startOnLoad: false, theme: "neutral", securityLevel: "strict" });
mermaid.run().then(() => { document.body.dataset.ready = 1; }).catch(e => { document.body.dataset.ready = 1; console.error(e); });
if (!document.querySelector(".mermaid")) document.body.dataset.ready = 1;</script>
</body></html>`;

const browser = await puppeteer.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless: true });
const pg = await browser.newPage();
pg.on("console", async (m) => { if (m.type() === "error") console.error("page:", m.text(), await Promise.all(m.args().map((a) => a.evaluate((x) => (x && x.message) || String(x)).catch(() => "")))); });
await pg.setContent(page, { waitUntil: "load" });
await pg.waitForSelector("body[data-ready]", { timeout: 60000 });
await pg.pdf({ path: out, format: "A4", printBackground: true, displayHeaderFooter: true,
  headerTemplate: `<div style="font-size:7pt;width:100%;text-align:right;margin-right:14mm;color:#888">${title}</div>`,
  footerTemplate: '<div style="font-size:7pt;width:100%;text-align:center;color:#888"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  margin: { top: "16mm", bottom: "18mm", left: "14mm", right: "14mm" } });
await browser.close();
console.log("wrote", out);
