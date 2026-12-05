// Browser tests: axe-core accessibility scan, responsive overflow, language switching,
// contact-form validation, reduced motion, and screenshots.
// Setup (dev only, not deployed):  cd tests && npm install
// Run:   node tests/browser.mjs [baseUrl]
//   baseUrl defaults to a local static server on site/; pass the public HTTPS URL to test the deployed site.
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer-core";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const site = path.join(root, "site");
const outDir = path.join(root, "docs", "evidence");
fs.mkdirSync(path.join(outDir, "screenshots"), { recursive: true });
const axeSource = fs.readFileSync(path.join(here, "node_modules", "axe-core", "axe.min.js"), "utf8");

const LANGS = ["kk", "ru", "en"];
const PAGES = ["index", "education", "projects", "activities", "plans", "contact"];
const CHROME = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".svg": "image/svg+xml", ".xml": "application/xml", ".txt": "text/plain", ".webp": "image/webp", ".jpg": "image/jpeg", ".png": "image/png" };

let base = process.argv[2];
let server;
if (!base) {
  server = http.createServer((req, res) => {
    let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
    let f = path.join(site, p);
    if (f !== site && !f.startsWith(site + path.sep)) { res.writeHead(403).end(); return; }
    if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
    if (!fs.existsSync(f)) { res.writeHead(404, { "content-type": TYPES[".html"] }); fs.createReadStream(path.join(site, "404.html")).pipe(res); return; }
    res.writeHead(200, { "content-type": TYPES[path.extname(f)] || "application/octet-stream" });
    fs.createReadStream(f).pipe(res);
  }).listen(0);
  base = `http://localhost:${server.address().port}`;
}
base = base.replace(/\/$/, "");
const tag = process.argv[2] ? "deployed" : "local";

const results = [];
const record = (id, name, ok, detail = "") => { results.push({ id, name, result: ok ? "PASS" : "FAIL", detail }); };

const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, args: ["--no-sandbox"] });
const page = await browser.newPage();
const consoleErrors = [];
page.on("pageerror", (e) => consoleErrors.push(String(e)));
page.on("console", (m) => { const src = m.location()?.url || ""; if (m.type() === "error" && !src.includes("does-not-exist")) consoleErrors.push(`${src}: ${m.text()}`); });

// B-01 axe-core on all 18 pages (desktop) — serious/critical violations
{
  await page.setViewport({ width: 1440, height: 900 });
  const bad = [];
  let total = 0;
  for (const l of LANGS) for (const p of PAGES) {
    await page.goto(`${base}/${l}/${p}.html`, { waitUntil: "networkidle0" });
    // finish scroll-reveal transitions first, otherwise axe measures half-faded text (flaky contrast results)
    await page.evaluate(() => document.querySelectorAll(".reveal").forEach((e) => e.classList.add("is-visible")));
    await new Promise((r) => setTimeout(r, 900));
    await page.evaluate(axeSource);
    const r = await page.evaluate(async () => (await window.axe.run(document, { runOnly: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"] })).violations.map((v) => ({ id: v.id, impact: v.impact, n: v.nodes.length })));
    total += r.length;
    for (const v of r) if (v.impact === "serious" || v.impact === "critical") bad.push(`${l}/${p}: ${v.id} (${v.n})`);
  }
  record("B-01", "axe-core: 0 serious/critical WCAG 2.1 AA violations on 18 pages (desktop)", bad.length === 0, bad.slice(0, 8).join("; ") || `${total} minor/moderate findings`);
}

// B-02 no horizontal overflow at 320 / 375 / 768 / 1440
{
  const bad = [];
  for (const w of [320, 375, 768, 1440]) {
    await page.setViewport({ width: w, height: 800, isMobile: w < 768, hasTouch: w < 768 });
    for (const l of LANGS) for (const p of PAGES) {
      await page.goto(`${base}/${l}/${p}.html`, { waitUntil: "networkidle0" });
      const o = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (o > 1) bad.push(`${w}px ${l}/${p} +${o}px`);
    }
  }
  record("B-02", "No horizontal scrolling at 320, 375, 768 and 1440 px (all 18 pages)", bad.length === 0, bad.slice(0, 8).join("; "));
}

// B-03 mobile menu: aria-expanded toggles, Esc closes, nav visible
{
  await page.setViewport({ width: 375, height: 812, isMobile: true, hasTouch: true });
  await page.goto(`${base}/en/index.html`, { waitUntil: "networkidle0" });
  const btnSel = "button[aria-expanded]";
  const before = await page.$eval(btnSel, (b) => b.getAttribute("aria-expanded"));
  await page.click(btnSel);
  await new Promise((r) => setTimeout(r, 400));
  const after = await page.$eval(btnSel, (b) => b.getAttribute("aria-expanded"));
  await page.screenshot({ path: path.join(outDir, "screenshots", `${tag}-mobile-menu-en.png`) });
  await page.keyboard.press("Escape");
  await new Promise((r) => setTimeout(r, 300));
  const esc = await page.$eval(btnSel, (b) => b.getAttribute("aria-expanded"));
  const focused = await page.evaluate(() => document.activeElement?.hasAttribute("aria-expanded"));
  record("B-03", "Mobile menu: aria-expanded false→true, Esc closes and returns focus", before === "false" && after === "true" && esc === "false" && focused, `${before}→${after}→${esc}, focus on button: ${focused}`);
}

// B-04 language switch keeps the same page and is remembered at root
{
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${base}/kk/projects.html`, { waitUntil: "networkidle0" });
  await Promise.all([page.waitForNavigation({ waitUntil: "networkidle0" }), page.click('a[hreflang="ru"]')]);
  const url1 = page.url();
  const lang1 = await page.$eval("html", (h) => h.lang);
  await page.goto(`${base}/`, { waitUntil: "networkidle0" });
  await new Promise((r) => setTimeout(r, 500));
  const url2 = page.url();
  record("B-04", "Switching KK→RU on Projects opens /ru/projects.html; root then redirects to saved RU", url1.endsWith("/ru/projects.html") && lang1 === "ru" && /\/ru\/(index\.html)?$/.test(url2), `${url1.replace(base, "")} lang=${lang1}; root → ${url2.replace(base, "")}`);
}

// B-05 root redirect uses browser language when nothing saved
{
  const ctx = await browser.createBrowserContext();
  const p2 = await ctx.newPage();
  await p2.setExtraHTTPHeaders({ "Accept-Language": "kk-KZ,kk;q=0.9" });
  await p2.evaluateOnNewDocument(() => { Object.defineProperty(navigator, "languages", { get: () => ["kk-KZ", "kk"] }); });
  await p2.goto(`${base}/`, { waitUntil: "networkidle0" });
  await new Promise((r) => setTimeout(r, 500));
  const u = p2.url();
  await ctx.close();
  record("B-05", "Root redirects a Kazakh-language browser to /kk/", /\/kk\/(index\.html)?$/.test(u), u.replace(base, ""));
}

// B-06 contact form validation (empty → localized errors, focus first invalid; valid → no errors)
{
  const details = [];
  let ok = true;
  for (const l of LANGS) {
    await page.goto(`${base}/${l}/contact.html`, { waitUntil: "networkidle0" });
    await page.$eval("form", (f) => f.scrollIntoView());
    await page.click("form [type=submit]");
    await new Promise((r) => setTimeout(r, 200));
    const st = await page.evaluate(() => {
      const inv = [...document.querySelectorAll("form [aria-invalid=true]")].map((e) => e.id);
      const msgs = [...document.querySelectorAll("form .field-error, form [role=alert], form .error")].map((e) => e.textContent.trim()).filter(Boolean);
      return { inv, msgs, active: document.activeElement?.id };
    });
    if (st.inv.length < 3 || st.msgs.length === 0 || st.active !== st.inv[0]) ok = false;
    details.push(`${l}: ${st.inv.length} invalid, "${st.msgs[0] || ""}"`);
    if (l === "en") {
      await page.type("form input[type=email]", "not-an-email");
      await page.click("form [type=submit]");
      const emailMsg = await page.evaluate(() => document.querySelector("form input[type=email]")?.getAttribute("aria-invalid"));
      if (emailMsg !== "true") ok = false;
      await page.screenshot({ path: path.join(outDir, "screenshots", `${tag}-form-validation-en.png`) });
    }
  }
  record("B-06", "Contact form shows localized errors in KK/RU/EN, marks aria-invalid and focuses first invalid field", ok, details.join("; "));
}

// B-07 reduced motion disables animations
{
  await page.emulateMediaFeatures([{ name: "prefers-reduced-motion", value: "reduce" }]);
  await page.goto(`${base}/en/index.html`, { waitUntil: "networkidle0" });
  const anim = await page.evaluate(() => {
    let running = document.getAnimations().filter((a) => a.playState === "running" && (a.effect?.getTiming().iterations === Infinity)).length;
    const hidden = [...document.querySelectorAll(".reveal")].filter((e) => getComputedStyle(e).opacity === "0").length;
    return { running, hidden };
  });
  await page.emulateMediaFeatures([{ name: "prefers-reduced-motion", value: "no-preference" }]);
  record("B-07", "prefers-reduced-motion: no infinite animations, no hidden reveal content", anim.running === 0 && anim.hidden === 0, JSON.stringify(anim));
}

// B-08 keyboard: first Tab focuses skip link, focus ring visible
{
  await page.goto(`${base}/ru/education.html`, { waitUntil: "networkidle0" });
  await page.keyboard.press("Tab");
  const s = await page.evaluate(() => { const a = document.activeElement; const cs = getComputedStyle(a); return { cls: a.className, txt: a.textContent.trim(), outline: cs.outlineStyle !== "none" || cs.boxShadow !== "none" }; });
  record("B-08", "First Tab focuses visible 'skip to content' link with focus style", /skip/.test(s.cls) && s.outline, `${s.txt} (outline ${s.outline})`);
}

// B-09 404 handling
{
  const r = await page.goto(`${base}/does-not-exist-xyz.html`, { waitUntil: "networkidle0" });
  const has = await page.evaluate(() => ["kk", "ru", "en"].every((l) => document.querySelector(`[lang=${l}]`)));
  record("B-09", "Unknown URL returns HTTP 404 with trilingual page", r.status() === 404 && has, `status ${r.status()}`);
}

// B-10 JavaScript disabled: content and navigation still work
{
  const ctx = await browser.createBrowserContext();
  const p3 = await ctx.newPage();
  await p3.setJavaScriptEnabled(false);
  await p3.goto(`${base}/en/education.html`, { waitUntil: "networkidle0" });
  const vis = await p3.evaluate(() => { const m = document.querySelector("main"); if (!m) return { len: 0, hidden: -1, links: 0, note: "no <main>: " + document.title + " " + document.body.innerText.slice(0, 80) }; const hidden = [...m.querySelectorAll("*")].filter((e) => getComputedStyle(e).opacity === "0").length; return { len: m.innerText.length, hidden, links: document.querySelectorAll("nav a").length }; });
  await p3.goto(`${base}/`, { waitUntil: "networkidle0" });
  const rootLinks = await p3.$$eval("a[hreflang]", (as) => as.length);
  await ctx.close();
  record("B-10", "Without JavaScript all content is visible and root shows 3 language links", vis.len > 500 && vis.hidden === 0 && rootLinks >= 3, JSON.stringify({ ...vis, rootLinks }));
}

// B-12 (deployed only) HTTPS, HTTP→HTTPS redirect, security headers, cookies
if (process.argv[2]) {
  const resp = await page.goto(`${base}/en/index.html`, { waitUntil: "networkidle0" });
  const h = resp.headers();
  const need = ["content-security-policy", "x-content-type-options", "x-frame-options", "referrer-policy", "permissions-policy", "strict-transport-security"];
  const missing = need.filter((k) => !h[k]);
  const cookies = (await page.cookies()).map((c) => `${c.name} (${c.domain})`);
  let redirect = "n/a";
  try {
    const r2 = await page.goto(base.replace("https://", "http://") + "/en/index.html", { waitUntil: "networkidle0" });
    redirect = page.url().startsWith("https://") ? "→ https" : `stays ${page.url()}`;
  } catch (e) { redirect = String(e).slice(0, 80); }
  record("B-12", "Deployed: HTTPS, HTTP redirects to HTTPS, security headers present; cookies recorded",
    base.startsWith("https://") && missing.length === 0 && redirect === "→ https",
    `missing headers: [${missing.join(", ")}]; http ${redirect}; cookies: [${cookies.join(", ")}]; server: ${h.server || "?"}`);
}

// B-11 no console errors on all pages
record("B-11", "No JavaScript errors in console across the run", consoleErrors.length === 0, consoleErrors.slice(0, 3).join(" | "));

// Screenshots: every page desktop + mobile in every language (home & contact for all, others en)
{
  for (const l of LANGS) for (const p of PAGES) {
    for (const [w, h, name] of [[1440, 900, "desktop"], [375, 812, "mobile"]]) {
      if (!(p === "index" || l === "en" || p === "education")) continue;
      await page.setViewport({ width: w, height: h, isMobile: w < 768, hasTouch: w < 768 });
      await page.goto(`${base}/${l}/${p}.html`, { waitUntil: "networkidle0" });
      await page.evaluate(() => document.querySelectorAll(".reveal").forEach((e) => e.classList.add("is-visible")));
      await new Promise((r) => setTimeout(r, 900));
      await page.screenshot({ path: path.join(outDir, "screenshots", `${tag}-${name}-${l}-${p}.png`) });
    }
  }
  await page.setViewport({ width: 1440, height: 900 });
  await page.emulateMediaFeatures([{ name: "prefers-color-scheme", value: "light" }]);
  await page.evaluate(() => localStorage.setItem("theme", "light"));
  await page.goto(`${base}/en/index.html`, { waitUntil: "networkidle0" });
  await new Promise((r) => setTimeout(r, 900));
  await page.screenshot({ path: path.join(outDir, "screenshots", `${tag}-desktop-en-index-light.png`) });
  await page.evaluate(() => localStorage.removeItem("theme"));
}

await browser.close();
server?.close();

const w = Math.max(...results.map((r) => r.name.length));
for (const r of results) console.log(`${r.id}  ${r.result}  ${r.name.padEnd(w)}  ${r.detail}`);
const failed = results.filter((r) => r.result === "FAIL").length;
console.log(`\n${results.length - failed}/${results.length} browser checks passed (${base})`);
fs.writeFileSync(path.join(outDir, `browser-results-${tag}.json`), JSON.stringify({ base, date: new Date().toISOString(), results }, null, 2));
process.exit(failed ? 1 : 0);
