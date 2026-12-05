# T8 · Deployment and launch

## Release record

| Item | Value |
|---|---|
| Public URL | **https://alikhansagat.free.nf** (redirects to `/kk/`, `/ru/` or `/en/` by saved/browser language) |
| Hosting | InfinityFree free plan, account `if0_43622496`, free subdomain `alikhansagat.free.nf` |
| HTTPS | InfinityFree system-wide certificate for free subdomains (Let's Encrypt); `.htaccess` HTTP→HTTPS redirect |
| Repository | https://github.com/Alihansagat/personal-website (public) |
| Release | Git tag `v1.2` (skills from GitHub; `v1.1` portrait + projects; `v1.0` first full release); final commit id in `submission/04_Demo.txt` |
| Earlier tags | `v0.1` first AI-generated output · `v0.2` first deployed prototype (checkpoint #3) |
| Launch date | 2026-12-06 |
| Deployment method | `python3 src/build.py` → `python3 tests/check_site.py` → zip contents of `site/` → InfinityFree File Manager → `htdocs` → **Upload & Unzip** (27 files incl. portrait). Alternative: `scripts/deploy_ftp.sh` |

## Deployment steps performed

1. Created InfinityFree account (sign-in and CAPTCHA by the student), then a free hosting account with
   subdomain `alikhansagat.free.nf` — 2026-12-05.
2. Checked *SSL Certificates*: InfinityFree states that free subdomains are covered by a system-wide certificate,
   so no manual certificate was needed.
3. Set `base_url` in `src/content/site.json`, rebuilt, uploaded the prototype (tag `v0.2`) and verified it in Chrome:
   root redirected to `/ru/` (browser language Russian) over HTTPS.
4. Ran the browser suite against the live URL, found the hosting anti-bot behaviour (D-03), applied the
   review fixes, re-uploaded, re-ran the suite (11/12, see `docs/04-testing.md` §3).
5. Iteration 3: added the portrait photo, rebuilt, re-uploaded (Upload & Unzip), verified the Kazakh home page in Chrome
   and re-ran the deployed suite.
6. Student review of the live site: Kazakh name corrected to «Алихан», SafeDeal and the parking-occupancy
   project added; rebuilt, re-uploaded, verified `/kk/projects.html` in Chrome, re-ran the deployed suite.
7. Skills list rebuilt from GitHub evidence (5 groups); redeployed, verified `/en/projects.html`, deployed suite 11/12.

## Post-deployment verification

| Check | How | Result |
|---|---|---|
| Every language and page reachable | B-02/B-04/B-05 on live URL (54 page loads) | PASS |
| Assets (CSS, JS, favicon) load, versioned URLs | B-11 no errors; HTML references `style.css?v=…` | PASS |
| Forms | B-06 on live URL, KK/RU/EN | PASS |
| Mobile layout | B-02/B-03 at 320/375 px; screenshots `deployed-mobile-*.png` | PASS |
| Security headers / HTTPS | B-12 | PASS |
| Kazakh/Cyrillic characters | Screenshots `deployed-*-kk-*.png` | PASS |
| 404 | B-09 | PASS |

## Screenshots

`docs/evidence/screenshots/deployed-desktop-{kk,ru,en}-index.png`, `deployed-desktop-en-*.png` (all pages),
`deployed-mobile-*.png`, `deployed-mobile-menu-en.png`, `deployed-form-validation-en.png`,
`deployed-desktop-en-index-light.png` (light theme). A selection is embedded in `submission/01_Report.pdf`.

## Hosting limitations

- **JavaScript required by the host:** InfinityFree serves a JS challenge and sets a `__test` cookie before the
  real page; visitors with JavaScript disabled and most non-browser clients (e.g. `curl`) cannot reach the site.
- **Shared domain & certificate:** the certificate is managed by InfinityFree; HSTS kept short (1 day) for that reason.
- **No outgoing e-mail / server logic needed:** the contact form uses `mailto:` (free plan blocks PHP mail).
- **DNS propagation:** new subdomains can take up to 72 h to resolve everywhere.
- **Resource limits:** free plan daily hit limits; acceptable for a personal site.
- InfinityFree's default `index2.html` placeholder remains in `htdocs` (not linked; harmless).
