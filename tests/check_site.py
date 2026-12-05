#!/usr/bin/env python3
"""Automated static checks for the generated site (standard library only).

Run:  python3 tests/check_site.py            (exit code 1 on any failure)
      python3 tests/check_site.py --json out.json
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
CONTENT = ROOT / "src" / "content"
LANGS = ["kk", "ru", "en"]
PAGES = ["index", "education", "projects", "activities", "plans", "contact"]
ALLOWED_EXTERNAL = {"github.com", "www.github.com", "linkedin.com", "www.linkedin.com"}
KAZAKH_LETTERS = set("әғқңөұүһіӘҒҚҢӨҰҮҺІ")
MAX_PAGE_BYTES = 150 * 1024
MSG_KEYS = ["data-msg-name-required", "data-msg-name-short", "data-msg-email-required", "data-msg-email-invalid",
            "data-msg-message-required", "data-msg-message-short", "data-msg-summary"]


class Doc(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict]] = []
        self.title = ""
        self._in_title = False
        self.inline_scripts: list[str] = []
        self._in_script = False
        self._script_buf = ""
        self.h1 = 0
        self.text = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        self.tags.append((tag, a))
        if tag == "title":
            self._in_title = True
        if tag == "h1":
            self.h1 += 1
        if tag == "script" and "src" not in a and a.get("type", "") != "application/ld+json":
            self._in_script, self._script_buf = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_script:
            self.inline_scripts.append(self._script_buf)
            self._in_script = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_script:
            self._script_buf += data
        else:
            self.text.append(data)

    def find(self, tag, **attrs):
        return [a for t, a in self.tags if t == tag and all(a.get(k) == v for k, v in attrs.items())]


def parse(path: Path) -> Doc:
    d = Doc()
    d.feed(path.read_text(encoding="utf-8"))
    return d


results: list[dict] = []


def check(test_id: str, name: str, ok: bool, detail: str = "") -> None:
    results.append({"id": test_id, "name": name, "result": "PASS" if ok else "FAIL", "detail": detail})


def shape(x):
    if isinstance(x, dict):
        return {k: shape(v) for k, v in sorted(x.items())}
    if isinstance(x, list):
        return [shape(v) for v in x]
    return type(x).__name__


def all_pages():
    for lang in LANGS:
        for page in PAGES:
            yield lang, page, SITE / lang / f"{page}.html"


def main() -> int:
    # A-01 translation parity
    data = {l: json.loads((CONTENT / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}
    base = shape(data["en"])
    bad = [l for l in LANGS if shape(data[l]) != base]
    check("A-01", "All languages have identical content keys/structure", not bad, f"mismatch: {bad}" if bad else "kk=ru=en")

    # A-02 every page exists
    missing = [str(p.relative_to(SITE)) for _, _, p in all_pages() if not p.exists()]
    for extra in ["index.html", "404.html", "sitemap.xml", "robots.txt", ".htaccess"]:
        if not (SITE / extra).exists():
            missing.append(extra)
    check("A-02", "All 18 pages + root, 404, sitemap, robots, .htaccess exist", not missing, ", ".join(missing))
    if missing:
        return report()

    docs = {(l, p): parse(path) for l, p, path in all_pages()}

    # A-03 lang attribute, charset, title, description
    errs = []
    titles = {}
    for (l, p), d in docs.items():
        html = d.find("html")
        if not html or html[0].get("lang") != l:
            errs.append(f"{l}/{p}: lang")
        if not d.find("meta", charset="utf-8"):
            errs.append(f"{l}/{p}: charset")
        if not d.title.strip():
            errs.append(f"{l}/{p}: empty title")
        titles.setdefault(d.title.strip(), []).append(f"{l}/{p}")
        if not [m for m in d.find("meta", name="description") if m.get("content", "").strip()]:
            errs.append(f"{l}/{p}: description")
    dup = [v for v in titles.values() if len(v) > 1]
    if dup:
        errs.append(f"duplicate titles {dup}")
    check("A-03", "Correct <html lang>, UTF-8, unique <title>, meta description on every page", not errs, "; ".join(errs[:6]))

    # A-04 hreflang alternates + language switcher to same page
    errs = []
    for (l, p), d in docs.items():
        alts = {a.get("hreflang"): a.get("href") for a in d.find("link", rel="alternate")}
        for need in LANGS + ["x-default"]:
            if need not in alts:
                errs.append(f"{l}/{p}: hreflang {need}")
        hrefs = [a.get("href", "") for a in d.find("a") if a.get("hreflang")]
        for other in LANGS:
            if other != l and not any(h.endswith(f"{other}/{p}.html") or h.endswith(f"{other}/") and p == "index" for h in hrefs):
                errs.append(f"{l}/{p}: no switch link to {other}")
    check("A-04", "Language switcher on every page links to the same page in other languages; hreflang present", not errs, "; ".join(errs[:6]))

    # A-05 internal links and assets resolve
    errs = []
    html_files = list(SITE.rglob("*.html"))
    for f in html_files:
        d = parse(f)
        for tag, a in d.tags:
            for attr in ("href", "src"):
                v = a.get(attr)
                if not v or v.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
                    continue
                u = urlparse(v)
                if u.scheme in ("http", "https"):
                    continue
                target = (f.parent / u.path).resolve() if not u.path.startswith("/") else (SITE / u.path.lstrip("/")).resolve()
                if target.is_dir():
                    target = target / "index.html"
                if not target.exists():
                    errs.append(f"{f.relative_to(SITE)} → {v}")
    check("A-05", "No broken internal links or missing assets", not errs, "; ".join(errs[:6]) or f"{len(html_files)} files scanned")

    # A-06 external links: allowed hosts only, safe target=_blank
    errs = []
    for f in html_files:
        d = parse(f)
        for a in d.find("a"):
            u = urlparse(a.get("href", ""))
            if u.scheme == "javascript":
                errs.append(f"{f.name}: javascript: URL")
            if u.scheme in ("http", "https"):
                if u.netloc not in ALLOWED_EXTERNAL:
                    errs.append(f"{f.name}: host {u.netloc}")
                if u.scheme != "https":
                    errs.append(f"{f.name}: insecure {a.get('href')}")
                if a.get("target") == "_blank" and "noopener" not in a.get("rel", ""):
                    errs.append(f"{f.name}: missing noopener")
        for tag in ("script", "link", "img", "iframe"):
            for a in d.find(tag):
                for attr in ("src", "href"):
                    if urlparse(a.get(attr, "")).scheme in ("http", "https") and not (tag == "link" and a.get("rel") in ("alternate", "canonical")):
                        errs.append(f"{f.name}: third-party {tag} {a.get(attr)}")
    check("A-06", "External links only to GitHub/LinkedIn over HTTPS with rel=noopener; no third-party resources", not errs, "; ".join(errs[:6]))

    # A-07 accessibility basics
    errs = []
    for (l, p), d in docs.items():
        if d.h1 != 1:
            errs.append(f"{l}/{p}: h1×{d.h1}")
        for img in d.find("img"):
            if "alt" not in img:
                errs.append(f"{l}/{p}: img without alt")
        if not d.find("main"):
            errs.append(f"{l}/{p}: no <main>")
        if not [a for a in d.find("a") if a.get("class", "").find("skip") >= 0]:
            errs.append(f"{l}/{p}: no skip link")
        if not [a for a in d.find("a") if a.get("aria-current") == "page"]:
            errs.append(f"{l}/{p}: no aria-current")
        btn = [b for b in d.find("button") if "aria-expanded" in b]
        if not btn:
            errs.append(f"{l}/{p}: menu button without aria-expanded")
    check("A-07", "One h1, <main>, skip link, aria-current, alt text, aria-expanded menu on every page", not errs, "; ".join(errs[:6]))

    # A-08 contact form labels + localized messages
    errs = []
    for l in LANGS:
        d = docs[(l, "contact")]
        forms = d.find("form")
        if not forms:
            errs.append(f"{l}: no form")
            continue
        ids = [a.get("id") for t, a in d.tags if t in ("input", "textarea") and a.get("type") not in ("hidden", "submit")]
        labels = {a.get("for") for a in d.find("label")}
        for i in ids:
            if i not in labels:
                errs.append(f"{l}: field {i} has no label")
        form = forms[0]
        for key in MSG_KEYS:
            if not form.get(key, "").strip():
                errs.append(f"{l}: missing {key}")
    for key in MSG_KEYS:
        vals = {l: docs[(l, "contact")].find("form")[0].get(key) for l in LANGS if docs[(l, "contact")].find("form")}
        if len(set(vals.values())) != len(vals):
            errs.append(f"{key} not translated (same text in several languages)")
    check("A-08", "Contact form fields have labels; 7 validation messages present and different in KK/RU/EN", not errs, "; ".join(errs))

    # A-09 privacy
    errs = []
    blob = "\n".join(p.read_text(encoding="utf-8") for p in SITE.rglob("*") if p.is_file() and p.suffix in (".html", ".js", ".css", ".xml", ".txt"))
    if re.search(r"\bGPA\b", blob):
        errs.append("GPA mentioned")
    if re.search(r"\+?7[\s-]?\(?7\d{2}\)?[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}", blob):
        errs.append("phone-like number")
    if "alihansagat005@gmail.com" in blob:
        errs.append("plain e-mail address in output")
    if re.search(r"document\.cookie|google-analytics|gtag\(", blob):
        errs.append("cookies/analytics")
    check("A-09", "Privacy: no GPA, phone, plain e-mail, cookies or analytics in deployed files", not errs, "; ".join(errs))

    # A-10 Kazakh characters present + UTF-8 decodable
    kk_text = "".join("".join(docs[("kk", p)].text) for p in PAGES)
    n = sum(1 for ch in kk_text if ch in KAZAKH_LETTERS)
    check("A-10", "Kazakh pages contain Kazakh-specific letters (UTF-8)", n > 50, f"{n} Kazakh-specific letters")

    # A-11 page weight
    css = sum(p.stat().st_size for p in (SITE / "assets").rglob("*.css"))
    js = sum(p.stat().st_size for p in (SITE / "assets").rglob("*.js"))
    heavy = []
    biggest = 0
    for _, _, path in all_pages():
        total = path.stat().st_size + css + js
        biggest = max(biggest, total)
        if total > MAX_PAGE_BYTES:
            heavy.append(f"{path.relative_to(SITE)} {total//1024} KB")
    check("A-11", "Every page (HTML+CSS+JS) < 150 KB", not heavy, "; ".join(heavy) or f"largest {biggest/1024:.1f} KB")

    # A-12 security headers + CSP covers inline scripts
    ht = "\n".join(line for line in (SITE / ".htaccess").read_text(encoding="utf-8").splitlines() if not line.lstrip().startswith("#"))
    errs = []
    for f in html_files:
        if re.search(r"<[^>]+\sstyle=", f.read_text(encoding="utf-8")):
            errs.append(f"style attribute in {f.name} (blocked by CSP)")
    for h in ("Content-Security-Policy", "X-Content-Type-Options", "Referrer-Policy", "X-Frame-Options", "Permissions-Policy"):
        if not re.search(rf"^\s*Header\s+always\s+set\s+{h}\b", ht, re.M):
            errs.append(f"missing {h}")
    hashes = set()
    for f in html_files:
        for s in parse(f).inline_scripts:
            hashes.add("sha256-" + base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode())
    for h in hashes:
        if h not in ht:
            errs.append(f"inline script hash {h} not allowed by CSP")
    if "unsafe-inline" in re.sub(r"style-src[^;]*", "", ht):
        errs.append("unsafe-inline in script-src")
    check("A-12", "Security headers set; CSP allows inline scripts only by hash", not errs, "; ".join(errs) or f"{len(hashes)} inline script hash(es) allowed")

    # A-13 no secrets in repository
    errs = []
    pat = re.compile(r"(api[_-]?key|secret|passw(or)?d|token)\s*[:=]\s*['\"][^'\"]{6,}", re.I)
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and "node_modules" not in p.parts and p.suffix in (".py", ".js", ".mjs", ".json", ".sh", ".md", ".html", ".txt", ".htaccess", ""):
            try:
                if pat.search(p.read_text(encoding="utf-8")):
                    errs.append(str(p.relative_to(ROOT)))
            except (UnicodeDecodeError, OSError):
                pass
    check("A-13", "No hard-coded secrets in the repository", not errs, ", ".join(errs))

    # A-14 404 page trilingual
    d404 = parse(SITE / "404.html")
    langs404 = {a.get("lang") for t, a in d404.tags if a.get("lang")}
    home_links = {a.get("href") for a in d404.find("a")}
    missing_home = [l for l in LANGS if f"/{l}/index.html" not in home_links and f"/{l}/" not in home_links]
    check("A-14", "404 page contains all three languages and links to each home page", {"kk", "ru", "en"} <= langs404 and not missing_home,
          f"langs: {sorted(x for x in langs404 if x)}; missing home links: {missing_home}")

    return report()


def report() -> int:
    width = max(len(r["name"]) for r in results)
    for r in results:
        print(f"{r['id']}  {r['result']}  {r['name']:<{width}}  {r['detail']}")
    failed = [r for r in results if r["result"] == "FAIL"]
    print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
