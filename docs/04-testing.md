# T6 · Testing, security and quality

## 1. Test suites

| Suite | Command | Checks | Where it runs |
|---|---|---|---|
| Static checks (Python stdlib) | `python3 tests/check_site.py` | A-01 … A-14 | Generated `site/` + repository |
| Browser checks (puppeteer-core + axe-core, Chrome headless) | `node tests/browser.mjs [url]` | B-01 … B-12 | Local server **and** the deployed HTTPS site |
| Manual user test | Checklist in §5 | M-01 … M-08 | Real phone + laptop, another person |

Results are saved in `docs/evidence/browser-results-local.json` and `docs/evidence/browser-results-deployed.json`;
screenshots are in `docs/evidence/screenshots/` (`local-*` and `deployed-*`).

## 2. Test catalogue and results

Results of the final run (release `v1.2`). L = local build, D = deployed site https://alikhansagat.free.nf.

| Test | What is checked | Category | L | D |
|---|---|---|---|---|
| A-01 | KK/RU/EN content files have identical keys and list lengths | Three-language | PASS | n/a |
| A-02 | All 18 pages + root, 404, sitemap, robots, .htaccess exist | Navigation | PASS | n/a |
| A-03 | `<html lang>`, UTF-8, unique `<title>`, meta description on every page | Three-language / metadata | PASS | n/a |
| A-04 | Language switcher links to the same page in the other languages; hreflang + x-default | Three-language | PASS | n/a |
| A-05 | No broken internal links or missing assets | Links | PASS | n/a |
| A-06 | External links only to GitHub/LinkedIn, HTTPS, `rel=noopener`; no third-party resources; no `javascript:` | Links / security | PASS | n/a |
| A-07 | One h1, `<main>`, skip link, `aria-current`, alt text, `aria-expanded` menu | Accessibility | PASS | n/a |
| A-08 | Form fields labelled; 7 validation messages present and translated | Forms / three-language | PASS | n/a |
| A-09 | No GPA, phone numbers, plain e-mail, cookies/analytics in deployed files | Privacy | PASS | n/a |
| A-10 | Kazakh pages contain Kazakh-specific letters (ә ғ қ ң ө ұ ү һ і) | UTF-8 | PASS | n/a |
| A-11 | Each page (HTML + CSS + JS) < 150 KB | Performance | PASS | n/a |
| A-12 | CSP + security headers configured; no inline scripts/styles | Security | PASS | n/a |
| A-13 | No hard-coded secrets in repository | Security | PASS | n/a |
| A-14 | 404 page trilingual with links to each home page | Error handling | PASS | n/a |
| B-01 | axe-core WCAG 2.1 AA: 0 serious/critical violations on 18 pages | Accessibility | PASS | PASS |
| B-02 | No horizontal scroll at 320 / 375 / 768 / 1440 px (18 pages) | Responsive | PASS | PASS |
| B-03 | Mobile menu toggles `aria-expanded`, Esc closes, focus returns | Navigation / a11y | PASS | PASS |
| B-04 | KK→RU switch on Projects keeps the page; root remembers RU | Three-language | PASS | PASS |
| B-05 | Root redirects a Kazakh browser to `/kk/` | Three-language | PASS | PASS |
| B-06 | Empty / invalid form → localized errors, `aria-invalid`, focus first invalid (KK/RU/EN) | Forms | PASS | PASS |
| B-07 | `prefers-reduced-motion`: no infinite animations, nothing hidden | Accessibility | PASS | PASS |
| B-08 | First Tab focuses visible "skip to content" | Accessibility | PASS | PASS |
| B-09 | Unknown URL → HTTP 404 with trilingual page | Error handling | PASS | PASS |
| B-10 | Without JavaScript all content visible; root shows 3 language links | Graceful failure | PASS | FAIL* (host) |
| B-11 | No JavaScript console errors during the whole run | Quality | PASS | PASS |
| B-12 | Deployed only: HTTPS, HTTP→HTTPS redirect, security headers, cookies recorded | Deployed / security | n/a | PASS |
| X-01 | Browser compatibility: Chrome (automated), Safari, Firefox, mobile Safari/Chrome (manual M-07) | Compatibility | Chrome PASS | manual |

## 3. Deployed-site results

Run: `node tests/browser.mjs https://alikhansagat.free.nf` on 2026-12-06 against commit `72b896c` (release content incl. photo, SafeDeal, parking project and the GitHub-based skills list) (evidence: `docs/evidence/browser-results-deployed.json`, screenshots `deployed-*.png`).

| Test | Result | Detail |
|---|---|---|
| B-01 | PASS | 0 serious/critical, 0 minor axe findings on 18 deployed pages |
| B-02 | PASS | No horizontal scroll at 320/375/768/1440 px |
| B-03 | PASS | `aria-expanded` false→true→false, focus back on button |
| B-04 | PASS | `/ru/projects.html`, `lang=ru`; root → `/ru/index.html` |
| B-05 | PASS | Kazakh browser → `/kk/index.html` |
| B-06 | PASS | KK «Атыңызды енгізіңіз.» · RU «Введите ваше имя.» · EN "Please enter your name." |
| B-07 | PASS | 0 infinite animations, 0 hidden elements under reduced motion |
| B-08 | PASS | Skip link focused with visible outline |
| B-09 | PASS | HTTP 404 with trilingual page (Apache `ErrorDocument`) |
| B-10 | **FAIL (known hosting limitation, D-03)** | With JS disabled InfinityFree returns its challenge page: "This site requires Javascript to work, please enable Javascript in your browser". The same test passes locally, so the site itself degrades gracefully; the free host does not. Disclosed in the privacy statement. |
| B-11 | PASS | No console errors |
| B-12 | PASS | HTTPS ✓, `http://` → `https://` ✓, all 6 security headers present (CSP, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy, HSTS); server `openresty`; cookies: `__test` (set by the host's anti-bot check, not by the site) |

Kazakh and Cyrillic letters render correctly on the deployed pages (screenshots `deployed-desktop-kk-*.png`).

## 4. Requirements traceability (AC → test → result)

| AC | Requirement | Tests | Result |
|---|---|---|---|
| AC-01 | Intro visible on first screen | B-02 screenshots `*-index.png`, M-01 | PASS |
| AC-02 | Language selector in header | A-04, B-04 | PASS |
| AC-03 | Same page opens in chosen language, all text translated | A-01, A-03, A-04, A-08, B-04 | PASS |
| AC-04 | Root remembers chosen language | B-04 | PASS |
| AC-05 | `lang` + hreflang correct | A-03, A-04 | PASS |
| AC-06 | Education content incl. subjects and in-progress labels | A-02, screenshots `*-education.png`, M-02 | PASS |
| AC-07 | Project links open public repos safely | A-06; reviewer confirmed all 5 repo URLs return 200 | PASS |
| AC-08 | Localized form errors, focus first invalid | A-08, B-06 | PASS |
| AC-09 | Valid form opens pre-filled mail, nothing sent to server | B-06 (valid path), CSP `connect-src 'none'`, `form-action 'none'`, M-05 | PASS |
| AC-10 | Links + privacy statement on Contact | A-06, A-09, screenshots `*-contact.png` | PASS |
| AC-11 | No horizontal scroll at 375 px; menu announces state | B-02, B-03 | PASS |
| AC-12 | Skip link first, visible focus | A-07, B-08 | PASS |
| AC-13 | Reduced motion disables decoration | B-07 | PASS |
| AC-14 | Trilingual 404 with home links | A-14, B-09 | PASS |
| NFR-04/05 | Privacy, HTTPS, headers | A-09, A-12, A-13, B-12 | PASS (host cookie disclosed) |
| NFR-06 | < 150 KB per page | A-11 (largest ≈ 83 KB) | PASS |

## 5. Manual user testing (with another person)

To be carried out by the student with at least one other person on a real phone and laptop using the
public URL. Record the tester's first name (or initials), device and findings.

| ID | Task given to the tester | Expected | Tester / device | Observed | Defect? |
|---|---|---|---|---|---|
| M-01 | "Open the site and tell me who this is and what he studies." | Answers within ~10 s from the home screen | | | |
| M-02 | "Find which school he finished and which subjects are in progress." | Finds Education page | | | |
| M-03 | "Switch to Kazakh on the Projects page." | Stays on Projects, text in Kazakh | | | |
| M-04 | "Open one project on GitHub." | Repository opens in a new tab | | | |
| M-05 | "Send him a message with an empty e-mail field, then correctly." | Error shown, then mail app opens | | | |
| M-06 | "Use the site on your phone: menu, theme switch, scrolling." | Works, no horizontal scroll | | | |
| M-07 | Open in Safari / Firefox / phone browser | Looks the same, Kazakh letters correct | | | |
| M-08 | "Anything confusing or broken?" | Free feedback | | | |

## 6. Defect log

| ID | Found by | Description | Fix | Status |
|---|---|---|---|---|
| D-01 | Browser test B-11 (iteration 2) | Deliberate 404 from B-09 counted as a console error (test defect) | Filter console messages by source URL | Fixed |
| D-02 | Browser test B-01 | Flaky colour-contrast violations: axe measured text during the fade-in reveal | Complete reveal before running axe | Fixed |
| D-03 | Deployed test B-10 | With JS disabled, InfinityFree serves an anti-bot challenge instead of the site (no `<main>`) | Hosting limitation documented; privacy text updated (R-2) | Known limitation |
| D-04 | Self-review | Footer claimed "hand-built" — false for a vibe-coded site | Text changed in KK/RU/EN | Fixed |
| D-05 | Self-review | Generic / unverifiable project descriptions and a "PyTorch" tag | Rewritten from repository READMEs | Fixed |
| D-06 | Agentic review R-3 | Form could submit via GET without JS (personal data in URL) | Form JS-only, POST safeguard | Fixed |
| D-07 | Agentic review R-6 | Stale CSS/JS after redeploy (7-day cache, unversioned URLs) | Content-hash query string | Fixed |
| D-08 | Agentic review R-5 | Infinite marquee could not be paused by keyboard/touch | Pause button | Fixed |
| D-09 | Student review of the Kazakh version | Name written as «Әлихан» in Kazakh; the student's name in Kazakh is «Алихан» (AI had assumed the Kazakh spelling of the prompt) | Replaced in `kk.json` (15 places), rebuilt and redeployed | Fixed |
| D-10 | Student review | Project SafeDeal (public team repository) was missing from the Projects page | Added in KK/RU/EN from the repository README, marked as a team project of 3 students | Fixed |
| D-11 | Student review | Deep Learning course project (parking occupancy detection, folder `Project_Parking` in the Deep-Learning repository) was missing | Added from its README / `model_metadata.json` (YOLO11n, CNRPark+EXT, test mAP50 0.99) | Fixed |
| D-12 | Student review | Skills list was too short (only the languages from the CV summary) | Rebuilt from GitHub evidence: language statistics of all 14 public repositories + profile README + CV. Added TypeScript, Java, C++, Dart, HTML/CSS, Angular, Flutter, DRF, JWT, SQLite, NumPy, pandas, Matplotlib, YOLO, Git, Docker Compose, DataGrip, Postman. Kotlin/Swift/Objective-C excluded: they are only Flutter-generated boilerplate in Near | Fixed |

## 7. Security and dependability review

| Area | Status |
|---|---|
| HTTPS | Site served over HTTPS (InfinityFree system-wide certificate for free subdomains); `.htaccess` redirects HTTP→HTTPS using the proxy-safe condition; HSTS `max-age=86400` |
| Headers | CSP (`default-src 'self'`, `script-src 'self'`, `connect-src 'none'`, `form-action 'none'`, `frame-ancestors 'none'`), `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`, `Cross-Origin-Opener-Policy` |
| Input validation | Client-side validation of name / e-mail / message with length limits; values only ever set via `textContent` or URL-encoded into `mailto:`; no server endpoint exists |
| Output encoding | Every template value escaped with `html.escape`; build rejects non-HTTPS URLs |
| Secrets | None in repository (A-13). Hosting/FTP passwords never stored; File Manager upload used; FTP script asks interactively and requires TLS |
| Authentication | Not implemented (no private content) — see decision D-04 |
| Graceful failure | Works without JS locally (content + navigation); trilingual 404; e-mail copy button fallback when no mail client |
| Backup | Source in Git + GitHub (`Alihansagat/personal-website`), release tag `v1.0`, deployable archive reproducible with `python3 src/build.py` |
