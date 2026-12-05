# Agentic review prompt (exact text sent to the reviewing agent)

Tool: Claude Code (desktop app), sub-agent `general-purpose`, model Claude Opus 5.5 · Date: 2026-12-05 · read-only, run in background

---

You are a senior code reviewer. Review the personal-website repository at:
<repository path>

READ-ONLY: do not modify, create or delete any files, and do not run git commands that change state.

Context (read these first): AGENTS.md (scope, repo map, conventions), docs/01-requirements.md (FR-01..13, NFR-01..08, AC-01..14), docs/02-privacy-ethics.md, docs/03-design.md. Code: src/build.py, src/templates.py, src/content/*.json, site/assets/js/main.js, site/assets/css/style.css, site/.htaccess, tests/check_site.py, tests/browser.mjs, scripts/deploy_ftp.sh. Generated output is in site/ (built by `python3 src/build.py`). Hosting target: InfinityFree free plan (Apache, .htaccess, no SSH), URL https://alikhansagat.free.nf.

Review against four lenses and report concrete, verifiable findings only:
1. Requirements — does each FR/NFR/AC actually hold? Cite the AC id.
2. Security — CSP/headers in .htaccess (including whether they would break or lock out the site on InfinityFree, e.g. HSTS or HTTPS redirect loops behind their proxy), XSS in templates/JS (innerHTML, unescaped values), mailto injection, secrets, deploy script safety.
3. Accessibility — semantics, ARIA, focus management, contrast, reduced motion, language attributes.
4. Maintainability — duplication, dead code, unused CSS/JS, magic values, build robustness.

You may run read-only commands such as `python3 src/build.py` into a temp copy? No — just run `python3 tests/check_site.py` (read-only) and read files.

Output format: a numbered list of findings, each with: ID (R-1, R-2…), severity (high/medium/low), lens, file:line, the problem, evidence (quote the code), and a concrete suggested fix. Then a short list of things that are done well. Max ~25 findings, most important first. Be precise — the author will verify every finding and will reject ones that are wrong.
