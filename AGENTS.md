# AGENTS.md — instructions for AI coding agents

This repository is the personal website of Alikhan Sagat (KBTU, Information Systems) built for
Software Engineering TSIS #01. Read this file before changing anything.

## Scope

- Static, trilingual (kk / ru / en) personal website: Home, Education, Projects, Activities, Plans, Contact, 404.
- Requirements live in `docs/01-requirements.md` (FR-xx, NFR-xx, US-xx, AC-xx). Every change must trace to one of them.
- Out of scope: authentication, databases, analytics, cookies, third-party scripts/fonts/CDNs.

## Repository map

| Path | Purpose |
|---|---|
| `src/content/{kk,ru,en}.json` | All visible text, one file per language, **identical key structure** |
| `src/content/site.json` | Language-independent data: links, repository URLs, e-mail parts, page list |
| `src/templates.py` | HTML templates (Python functions returning strings) |
| `src/build.py` | Generates `site/**.html`, `site/sitemap.xml` |
| `site/` | Deployable web root (upload its contents to InfinityFree `htdocs/`) |
| `site/assets/css/style.css`, `site/assets/js/main.js` | Hand-written styles and behaviour |
| `tests/check_site.py` | Automated checks (keys, lang, links, privacy, size, security) |
| `tests/browser.mjs` | Browser tests: axe-core, responsive, language switch, form, screenshots (dev only; `cd tests && npm install`) |
| `docs/` | Requirements, privacy, design, UML (Mermaid), testing, AI workflow, launch |
| `prompts/` | Exact prompts used for AI generation |
| `scripts/deploy_ftp.sh` | Uploads `site/` over FTP; asks for the password interactively |

## Commands

```bash
python3 src/build.py            # build all pages
python3 tests/check_site.py     # automated checks (must pass before commit)
python3 -m http.server -d site 8000   # local preview at http://localhost:8000
node tests/browser.mjs          # browser tests + screenshots (needs Chrome)
```

## Conventions

- Never edit generated HTML in `site/{kk,ru,en}/`, `site/index.html`, `site/404.html` by hand — edit JSON/templates and rebuild.
- Every new text key must be added to **all three** language files; the build fails otherwise.
- Escape every interpolated value with `html.escape` in templates. In JS never assign user input to `innerHTML`.
- No inline `<script>`/`style=""` except the tiny theme/redirect bootstraps whose hashes are allowed in the CSP in `.htaccess` (update the hash if you change them; `tests/check_site.py` verifies it).
- Content must be truthful and come from the owner. Never invent achievements, numbers or dates. Never publish grades, phone, address or IDs.
- Motion must be disabled under `prefers-reduced-motion: reduce`.
- Commit messages: Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`).

## Acceptance criteria

A change is done when `python3 tests/check_site.py` passes, the affected AC-xx in
`docs/01-requirements.md` still hold, and the page looks correct at 375 px and 1440 px in all three languages.
