#!/usr/bin/env python3
"""Build the static, trilingual personal website of Alikhan Sagat.

Usage:  python3 src/build.py

Reads   src/content/site.json and src/content/{kk,ru,en}.json
Writes  site/{kk,ru,en}/*.html, site/index.html, site/404.html,
        site/sitemap.xml, site/robots.txt

The build fails (exit code 1) if the language files do not have identical key
structure, so a missing translation can never be deployed. Python 3 standard
library only.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "src" / "content"
OUT = ROOT / "site"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import templates as T  # noqa: E402


class BuildError(Exception):
    pass


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise BuildError(f"{path.relative_to(ROOT)}: invalid JSON ({exc})") from exc


def load_site() -> dict:
    return load_json(CONTENT / "site.json")


def load_content(lang: str) -> dict:
    data = load_json(CONTENT / f"{lang}.json")
    if data.get("meta", {}).get("lang") != lang:
        raise BuildError(f"{lang}.json: meta.lang must be '{lang}'")
    return data


def _diff(a, b, path: str, out: list[str]) -> None:
    """Collect structural differences between two content trees."""
    if type(a) is not type(b):
        out.append(f"{path or '<root>'}: type {type(a).__name__} vs {type(b).__name__}")
        return
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            p = f"{path}.{k}" if path else k
            if k not in a:
                out.append(f"{p}: missing in reference")
            elif k not in b:
                out.append(f"{p}: missing")
            else:
                _diff(a[k], b[k], p, out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append(f"{path}: list length {len(a)} vs {len(b)}")
        for i, (x, y) in enumerate(zip(a, b)):
            _diff(x, y, f"{path}[{i}]", out)
    elif isinstance(a, str) and not b.strip():
        out.append(f"{path}: empty string")


def check_keys(langs: dict[str, dict], reference: str = "en") -> None:
    """Fail if any language differs in key structure from the reference language."""
    problems = []
    for lang, data in langs.items():
        if lang == reference:
            continue
        diffs: list[str] = []
        _diff(langs[reference], data, "", diffs)
        problems += [f"[{lang}] {d}" for d in diffs]
    if problems:
        raise BuildError("content key sets differ between languages:\n  " + "\n  ".join(problems))


def check_references(site: dict, langs: dict[str, dict]) -> None:
    """Every id used in site.json must have text in the language files."""
    t = langs["en"]
    missing = []
    for p in site["pages"]:
        if p["id"] not in t["nav"]:
            missing.append(f"nav.{p['id']}")
        if p["id"] not in t["pages"]:
            missing.append(f"pages.{p['id']}")
    missing += [f"education.subjects.{s['id']}" for s in site["subjects"] if s["id"] not in t["pages"]["education"]["subjects"]]
    missing += [f"projects.items.{p['id']}" for p in site["projects"] if p["id"] not in t["pages"]["projects"]["items"]]
    missing += [f"projects.skill_groups.{g}" for g in site["skills"] if g not in t["pages"]["projects"]["skill_groups"]]
    missing += [f"plans.languages.{l['id']}" for l in site["spoken_languages"] if l["id"] not in t["pages"]["plans"]["languages"]]
    if missing:
        raise BuildError("site.json references keys that have no text: " + ", ".join(missing))
    urls = list(site["links"].values()) + [p["repo"] for p in site["projects"]] + [site["base_url"]]
    insecure = [u for u in urls if not u.startswith("https://")]
    if insecure:
        raise BuildError("only https:// URLs are allowed in site.json: " + ", ".join(insecure))


def compute_stats(site: dict) -> list[tuple[str, int]]:
    """Home-page counters, derived from the data so they can never drift."""
    return [
        ("year", int(site["year_of_study"])),
        ("subjects", sum(1 for s in site["subjects"] if s["status"] == "done")),
        ("projects", len(site["projects"])),
        ("languages", len(site["spoken_languages"])),
    ]


def render_page(site: dict, langs: dict[str, dict], lang: str, page: str) -> str:
    ctx = {
        "lang": lang,
        "page": page,
        "t": langs[lang],
        "site": site,
        "contents": langs,
        "stats": compute_stats(site),
    }
    return T.layout(ctx, T.PAGE_RENDERERS[page](ctx))


def render_root(site: dict, langs: dict[str, dict]) -> str:
    return T.page_root(site, langs)


def render_404(site: dict, langs: dict[str, dict]) -> str:
    return T.page_404(site, langs)


def write_sitemap(site: dict) -> str:
    rows = []
    for p in site["pages"]:
        for lang in site["languages"]:
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{other}" href="{T.e(T.page_url(site, other, p["id"]))}"/>'
                for other in site["languages"]
            )
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{T.e(site["base_url"].rstrip("/") + "/")}"/>'
            rows.append(f'  <url>\n    <loc>{T.e(T.page_url(site, lang, p["id"]))}</loc>{alts}\n  </url>')
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows)
        + "\n</urlset>\n"
    )


def write_robots(site: dict) -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {site['base_url'].rstrip('/')}/sitemap.xml\n"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    try:
        site = load_site()
        digest = hashlib.sha256()
        for asset in ("assets/css/style.css", "assets/js/main.js"):
            digest.update((OUT / asset).read_bytes())
        T.ASSET_VERSION = digest.hexdigest()[:8]
        langs = {lang: load_content(lang) for lang in site["languages"]}
        check_keys(langs)
        check_references(site, langs)

        outputs: dict[Path, str] = {}
        for lang in site["languages"]:
            for p in site["pages"]:
                outputs[OUT / lang / p["file"]] = render_page(site, langs, lang, p["id"])
        outputs[OUT / "index.html"] = render_root(site, langs)
        outputs[OUT / "404.html"] = render_404(site, langs)
        outputs[OUT / "sitemap.xml"] = write_sitemap(site)
        outputs[OUT / "robots.txt"] = write_robots(site)

        # Privacy guard: the e-mail address must never appear as plain text.
        address = f'{site["email_parts"]["user"]}@{site["email_parts"]["domain"]}'
        leaks = [str(p.relative_to(ROOT)) for p, text in outputs.items() if address in text]
        if leaks:
            raise BuildError(f"plain e-mail address found in: {', '.join(leaks)}")
    except BuildError as exc:
        print(f"BUILD FAILED: {exc}", file=sys.stderr)
        return 1

    # Remove generated pages that are no longer produced (e.g. a page removed from site.json).
    for lang in site["languages"]:
        for stale in (OUT / lang).glob("*.html"):
            if stale not in outputs:
                stale.unlink()
                print(f"  removed stale {stale.relative_to(ROOT)}")
    for path, text in outputs.items():
        write(path, text)
    total = sum(len(t.encode("utf-8")) for t in outputs.values())
    print(f"Built {len(outputs)} files into {OUT.relative_to(ROOT)}/ ({total / 1024:.1f} KB)")
    for path in sorted(outputs):
        print(f"  {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
