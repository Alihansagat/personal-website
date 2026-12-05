# Agentic code review — reviewer's report

Reviewer: Claude Code sub-agent `general-purpose` (Claude Opus 5.5), read-only, 28 tool calls, ~8 min, 2026-12-05.
Prompt: `prompts/02-review-prompt.md`. Reviewed commit: `cd98f69`. Decisions: `docs/05-ai-workflow.md` §4.

The reviewer modified nothing. It reported that `python3 tests/check_site.py` passed 14/14 and that all five
GitHub repository URLs returned 200 (AC-07). From its own machine it could not reach https://alikhansagat.free.nf:
HTTPS gave "SSL_read: unexpected eof" and HTTP gave "Empty reply". It therefore asked for the hosting-specific
findings R-1 and R-2 to be verified on the live site.

## Findings (as reported, most important first)

**R-1 · medium · Security (hosting) · `site/.htaccess:29` (+ :4-9)**
- Problem: HSTS is set for one year on a free host whose certificate issuance and renewal the owner does not control. If the free.nf certificate is ever missing or expires, browsers that saw the header refuse the site for up to a year. The forced HTTPS redirect is live from the first deploy.
- Evidence: `Header always set Strict-Transport-Security "max-age=31536000"`
- Fix: Deploy without HSTS first and confirm HTTPS works on every path. Then start at `max-age=300` and raise it only after a certificate renewal has been observed. Never use `includeSubDomains`/`preload` on a shared parent domain.

**R-2 · medium · Requirements/Privacy · NFR-04, FR-11, AC-10, privacy text in `src/content/*.json`**
- Problem: The InfinityFree free plan may put a JavaScript anti-bot challenge in front of the site (`/aes.js`, a `__test` cookie, a redirect with `?i=1`). If so, "This site does not use cookies" is false, and "works without JavaScript" holds only locally.
- Fix: Run the browser tests against the live URL and inspect the cookies. If the cookie is set, change the privacy text in all three languages and in T2, and record the no-JS limitation.

**R-3 · medium · Security/Privacy · `src/templates.py:508-534`**
- Problem: The contact form is always rendered; only the notice is no-JS. The form has no `action`/`method` and its inputs have `name`. Without JS, a submit does `GET contact.html?name=…&email=…&message=…`, which puts personal data in the URL, history and logs wherever there is no CSP (for example the local `http.server` preview).
- Fix: Add the `js-only` class to the form; also add `method="post" action="#"`.

**R-4 · medium · FR-02 / Accessibility · `src/templates.py:105`**
- Problem: The page-hero eyebrow prints the internal English page id (`~/education`) on KK/RU pages, and it is read in the page's language.
- Fix: Mark it `aria-hidden="true"`, translate it, or add `lang="en"`.

**R-5 · medium · Accessibility (WCAG 2.2.2) · `style.css:820-828`, `:773-781`, `:306`**
- Problem: The marquee, monogram rings and brand gradient animate forever and pause only on mouse hover. `prefers-reduced-motion` covers AC-13 but not 2.2.2 (Pause, Stop, Hide).
- Fix: Add a pause/play button, or pause on `:focus-within`, or make the marquee static.

**R-6 · medium · Maintainability/Deployment · `.htaccess:38-39`, `templates.py:154-155`**
- Problem: CSS/JS are cached for 7 days at unversioned URLs while HTML is not cached, so returning visitors get new HTML with stale CSS/JS after a redeploy.
- Fix: Append a content-hash query string (`style.css?v=<hash8>`), or shorten the cache.

**R-7 · medium · Security (deploy) · `scripts/deploy_ftp.sh:27`**
- Problem: `--ssl` only *tries* TLS and silently falls back to plain FTP, sending the password in clear text.
- Fix: Use `--ssl-reqd`. If the server refuses, document that only plain FTP is available.

**R-8 · medium · Testing · `tests/check_site.py`**
- Problem: A-08 never uses its loop variable (any `data-msg*` attribute passes, and per-language differences are not checked). A-14 does not check the home links. A-12 matches header names anywhere, including comments, and never checks for `style=""` attributes.
- Fix: Check the 7 specific message keys and that they differ across languages; check `/{l}/index.html` links; parse only non-comment `Header` lines and fail on `style=`.

**R-9 · low · Testing evidence · `browser-results-local.json`, `browser.mjs:48`**
- Problem: The saved evidence shows B-11 FAIL. The filter uses `page.url()` at message time, which is racy during the B-09 navigation. B-01 also scans only dark desktop pages.
- Fix: Filter on `m.location()?.url`, re-run, and commit passing evidence.

**R-10 · medium · Traceability**
- Problem: `docs/04-testing.md`, `05-ai-workflow.md` and `06-launch.md` are referenced but do not exist.
- Fix: Add them, or mark them as pending.

**R-11 · low · Doc drift**
- Problem: AGENTS.md mentions inline bootstraps with CSP hashes, but none exist. T2 lists "Heart Disease Prediction", uses test ids T-03/T-12 and says tools run via `npx`. T3 gives CSS as ~25 KB (actually 39.6 KB) and JS as ~3 KB (actually 16.7 KB). `main.js` loads render-blocking in `<head>`.
- Fix: Update the docs; optionally split `main.js`.

**R-12 · low · A11y · `templates.py:242`, `main.js:73-79`**
- Problem: The theme toggle has a static label, so its state is not announced.
- Fix: Use `aria-pressed` or a dynamic label.

**R-13 · low · A11y · `main.js:248`**
- Problem: The counter starts at "0", so a screen reader can announce a wrong number.
- Fix: Put the real value in a visually hidden span and `aria-hidden` the animated one.

**R-14 · low · Correctness · `main.js:404`**
- Problem: `.replace('{name}', name)` interprets `$&`, `` $` `` and `$'` in the name.
- Fix: Use a replacer function, or split/join.

**R-15 · low · AC-09 · `templates.py:528`**
- Problem: `maxlength="1500"` with Cyrillic encodes to ~9,000 characters, and some mail handlers truncate long `mailto:` URLs.
- Fix: Lower the limit (~1000) or warn when the URL is too long.

**R-16 · low · Security hardening · `templates.py:84-90`, `check_site.py:154`**
- Problem: `ext_link` does not check the URL scheme; a `javascript:` URL would pass.
- Fix: Allow only `https://` in `site.json`; make A-06 fail on `javascript:`.

**R-17 · low · Build robustness · `templates.py:432/440`**
- Problem: The activity/hobby icon maps are keyed by content keys, so a new key gives a raw `KeyError`.
- Fix: Move the icon ids into `site.json` and validate them.

**R-18 · low · Build · `build.py:185-186`, `deploy_ftp.sh:30`**
- Problem: Stale generated pages are never removed and are still uploaded.
- Fix: Delete outputs that are no longer produced, or warn about them.

**R-19 · low · Duplication/dead config**
- Problem: The LANGS/PAGES lists are hard-coded in JS and both test files. `default_lang` and `meta.dir` are unused. There is an obsolete `example.com` check, and `render_root`/`render_404` are trivial wrappers.
- Fix: Derive the lists from `site.json` and remove the dead keys.

**R-20 · low · CSS**
- Problem: Redundant rules (`.eyebrow` light theme, `.timeline gap`, `.hobby text-align`) and raw rgba accent values with manual light overrides; `.subject-progress` has no light override.
- Fix: Add `--accent-*-rgb` tokens and delete the duplicates.

**R-21 · low · Headers · `.htaccess:27/23`**
- Problem: `interest-cohort=()` is retired (Chrome warns about it), and `img-src` allows `data:` although no data URIs are used.
- Fix: Remove both.

**R-22 · low · `templates.py:342`**
- Problem: `"0{i}"` produces "010" at 10 items.
- Fix: Use `{i:02d}`.

**R-23 · low · A11y/UX**
- Problem: `prefers-color-scheme: light` is ignored even though `color-scheme` advertises both schemes.
- Fix: Use `matchMedia` when no theme is saved.

**R-24 · low · Dev-only security · `browser.mjs:30`**
- Problem: The path-traversal guard is a prefix check, so `/../site-foo/x` passes.
- Fix: Compare against `site + path.sep`.

## Done well (as reported)

- **Escaping:** all template values go through `html.escape(quote=True)`. There is no `innerHTML`, `insertAdjacentHTML`, `document.write` or `eval`; error text uses `textContent`.
- **mailto:** subject and body are `encodeURIComponent`-encoded, so header injection is not possible; the address comes from build-time data attributes.
- **HTTPS redirect:** `%{HTTPS} off` AND `X-Forwarded-Proto !https` is the proxy-safe form and does not loop.
- **CSP:** strict (`script-src 'self'`, no `unsafe-inline`, `object-src 'none'`, `frame-ancestors 'none'`, `connect-src 'none'`). There are really no inline scripts or style attributes.
- **Build validation:** key parity, cross-references, the e-mail leak guard and empty strings are all checked before anything is written.
- **Deploy script:** the password is read with `read -s`, written to a 0600 temp netrc, and removed by `trap EXIT`; build and checks run before the upload.
- **Accessibility:** skip link, `main tabindex=-1`, one h1, `aria-current`, `aria-expanded`/`aria-controls`, Esc closes the menu and returns focus, `inert` while the menu is open, new-tab announcements, `aria-describedby`/`aria-invalid` on fields, `role=status` live regions, `lang` on mixed-language blocks.
- **Reduced motion:** handled in both CSS and JS.
- **Requirements:** AC-01–AC-14 hold except where noted, NFR-06 (largest page 81.2 KB) and NFR-08 (hreflang + x-default on every page and in the sitemap).
