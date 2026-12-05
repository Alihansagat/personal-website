# Alikhan Sagat — personal website

Trilingual (Қазақша / Русский / English) personal website of **Sagat Alikhan Askhatuly**, 3rd-year
Information Systems student at KBTU. Built for *Software Engineering — TSIS #01 (Vibe-coded personal website)*.

- **Live:** https://alikhansagat.free.nf (InfinityFree, free subdomain, HTTPS)
- **Vibe-coding platform:** Claude Code (desktop app) · model Claude Opus 5.5
- **Release:** tag `v1.2`

## Features

- 6 pages × 3 languages (Home, Education, Projects, Activities, Plans, Contact) + language entry page + trilingual 404
- Language switcher on every page → same page in the other language; choice remembered; root redirects by saved choice → browser language → English
- Dark/light theme, animated aurora background, scroll reveal, card tilt/glow, counters — all disabled under `prefers-reduced-motion`
- Accessible: skip link, landmarks, `aria-current`, keyboard menu (Esc closes), visible focus, labelled form with localized errors
- Private by design: the site sets no cookies (the free host adds one technical `__test` cookie), no analytics, CDNs or third-party requests; contact form opens the visitor's mail app (`mailto:`), nothing stored
- Strict security headers and CSP (`.htaccess`)

## Structure

```
src/content/{kk,ru,en}.json   all text (identical keys)       src/build.py      static site generator (stdlib only)
src/content/site.json         links, repos, page list          src/templates.py  HTML templates
site/                         deployable web root (generated HTML + assets/)
tests/check_site.py           14 static checks                 tests/browser.mjs 11 browser checks (axe-core, puppeteer-core)
docs/                         requirements, privacy, design, UML (Mermaid), testing, AI workflow, launch, reflection
prompts/                      exact initial prompt and first output     scripts/  deploy + PDF tooling
```

## Commands

```bash
python3 src/build.py                       # build site/
python3 tests/check_site.py                # static checks
python3 -m http.server -d site 8000        # preview at http://localhost:8000
cd tests && npm install && cd ..           # dev-only test dependencies
node tests/browser.mjs                     # browser tests vs local build
node tests/browser.mjs https://alikhansagat.free.nf   # browser tests vs deployed site
FTP_USER=if0_43622496 scripts/deploy_ftp.sh           # deploy over FTP (asks password)
```

Alternative deployment used for the release: zip the *contents* of `site/` and use InfinityFree
File Manager → `htdocs` → **Upload & Unzip**.

## Documentation map (TSIS tasks)

| Task | Where |
|---|---|
| T1 Requirements & Agile plan | `docs/01-requirements.md` |
| T2 Content, privacy, ethics | `docs/02-privacy-ethics.md` |
| T3 Design & UML | `docs/03-design.md`, `docs/diagrams/*.mmd`, wireframes `*.svg` |
| T4 Vibe-coded implementation | `prompts/`, `src/`, `site/`, `AGENTS.md` |
| T5 Three-language experience | `src/content/*.json`, test A-01/A-03/A-04/A-10, B-04/B-05 |
| T6 Testing, security, quality | `docs/04-testing.md`, `docs/evidence/` |
| T7 AI workflow & agentic review | `docs/05-ai-workflow.md` |
| T8 Deployment, launch, reflection | `docs/06-launch.md`, `docs/07-reflection.md` |

## Licence

Code: MIT (`LICENSE`). Personal texts and photos © 2026 Alikhan Sagat, all rights reserved.
No third-party code or assets are shipped in `site/`.
