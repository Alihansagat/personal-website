# T7 · AI workflow and agentic code review

**Vibe-coding platform:** Claude Code (Anthropic), desktop app, "Code" tab.
**Model:** Claude Opus 5.5 (`claude-opus-5-5`), used for both the main session and its sub-agents.
**Plan:** no paid subscription was bought for this assignment.
**Dates:** 2026-12-05 → 2026-12-06.

The full prompts and responses are in `submission/03_AI_Evidence.pdf`. This file summarizes the workflow and the review decisions.

## 1. Context engineering

I did not use vague prompts like "make me a website". Each AI step got:

- **Requirements:** `docs/01-requirements.md` with stable IDs: FR-01..13, NFR-01..08, US-01..08, AC-01..14.
- **Constraints:** `docs/02-privacy-ethics.md` (what must never be published) and `docs/03-design.md` (architecture and decisions D-01..D-05).
- **Repository map:** the planned file tree in the initial prompt and in `AGENTS.md`.
- **Relevant files only:** the component diagram and the wireframes. The reviewer got a list of the files to read and four review lenses.
- **Truthful content:** a fact list from my CV, marked "do NOT invent facts". Uncertain items, such as the plans, were marked as drafts.

## 2. AI-use record (exchanges)

| # | Phase | Tool / agent | Prompt summary | Output used | Problems found | Changes made / verification |
|---|---|---|---|---|---|---|
| E-1 | Planning | Claude Code main session | "Do this TSIS according to the requirements; ask questions." The 55-slide PDF was attached. | Breakdown of the 8 tasks and the 4 submission files; the list of personal facts needed; what the student must do personally | — | I answered the questions in E-2 |
| E-2 | Requirements & design | Main session | My personal facts (CV text), "make it beautiful with animations", hosting/GitHub access | Two clarifying questions; T1–T3 documents, UML, wireframes, AGENTS.md, tests | The CV contradicted itself about the school (Moldagaliyev lyceum vs "Daryn"), and its hobbies were the AI's guesses | I chose "Daryn + gold medal" and confirmed 3 real hobbies; the AI removed the GPAs (privacy rule) |
| E-3 | Implementation (first output) | Sub-agent `general-purpose` | `prompts/01-initial-prompt.md` (exact text) | v0.1, tag `v0.1` | The agent itself flagged 11 uncertainties | Resolved in E-7, see section 3 |
| E-4 | Deployment | Main session + built-in browser | "Registered" (InfinityFree) | Checked the dashboard; stopped at the CAPTCHA | CAPTCHA must be solved by a person | I solved it |
| E-5 | Deployment | Main session + Claude in Chrome | "Opened in Chrome, make it nice" | Hosting account `alikhansagat.free.nf` created | My prompt was ambiguous | The AI checked the open Chrome tab and continued there |
| E-6 | Review | Sub-agent (read-only, background) | `prompts/02-review-prompt.md` | 24 findings (R-1..R-24), `docs/evidence/agentic-review.md` | Some findings were speculative (R-1, R-2) or partly wrong (R-9) | Each finding verified; decisions in section 4 |
| E-7 | Implementation iteration 2 | Main session + `gh` CLI | Sub-agent report from E-3 | Project texts from the READMEs, GitHub repository, first deploy (`v0.2`) | v0.1 described Near only as "A mobile application"; the "PyTorch" tag was not verifiable | Rewrote the texts from the READMEs; replaced the tag with "NumPy" |
| E-8 | Testing, debugging, refactoring | Main session | Review report from E-6 | Commit `b057135`, stricter tests, deployed-site tests, docs | B-11: the deliberate 404 was counted as an error. B-01: flaky contrast during the fade-in. B-10: the host's JS challenge on the live site | Fixed the tests; corrected the privacy text; 14/14 static, 11/11 local, 11/12 deployed |
| E-9 | Student review of the live site | Main session + Chrome + `gh` | My portrait photo; "in Kazakh my name is Алихан"; "add SafeDeal"; "add the parking project from Deep Learning" | Cropped EXIF-free portrait with alt text in 3 languages; name fixed in 15 places; 2 projects added from their READMEs; redeployed (`v1.1`) | The photo showed bystanders and a badge with another person's name; the AI had used «Әлихан»; the parking project was not a separate repository but a folder in Deep-Learning | Cropped to me only; found `Project_Parking` and took facts from its README and `model_metadata.json`; 14/14 static, 11/11 local, deployed run (see `docs/04-testing.md`) |
| E-10 | Student review: skills | Main session + `gh` CLI | "I know more languages — check GitHub and my CV, there are many more technologies" | Skills rebuilt into 5 groups with 9 languages and ~36 technologies | GitHub's statistics include generated code (Kotlin/Swift/Objective-C in the Flutter template) | Excluded the generated languages; every listed item traced to a repository, my profile README or my CV |

## 3. How the v0.1 uncertainties were resolved

| v0.1 note | Resolution |
|---|---|
| `base_url` placeholder | Set to `https://alikhansagat.free.nf` |
| "Heart Disease Prediction" in T2 but not in content | Removed from T2; only the projects I named are shown |
| AVALAND "15 languages" ambiguous | The README says programming languages; the text now says so in all 3 languages |
| Near description too thin | Rewritten from its README (couples app, Flutter + Django REST) |
| Competition name translated by the AI | Kept; **to be checked by the student** against the official name |
| Plans shown as facts | Drafted from my interests; **to be confirmed by the student** before submission |
| Invented subject descriptions / tags | Tags replaced with technologies from the READMEs; subject descriptions are generic course summaries, **to be checked by the student** |
| Kazakh/Russian proofreading | AI pass done. Fix: «мұғаліммен/мұғалімсіз оқыту» → «бақыланатын/бақыланбайтын оқыту» (standard terms for supervised/unsupervised learning). **Final native-speaker read-through by the student** |

## 4. Agentic review: decisions

Full report: `docs/evidence/agentic-review.md`. I checked each finding against the code, the tests or the live site before deciding.

### Accepted (fixed in commit `b057135`)

| ID | Finding | Evidence I checked | Fix |
|---|---|---|---|
| R-3 | Without JS the form submits by GET, so personal data ends up in the URL | Code reading: `<form>` had no `method`/`action`, inputs have `name`, and the `no-js` CSS hid only the notice. The local preview server sends no CSP, so the browser default GET applies | Form is now `js-only`, with `method="post" action="#"` as a second safeguard |
| R-4 | The eyebrow showed the English page id on KK/RU pages and screen readers read it | `site/kk/education.html` contained `~/education` | Eyebrow is decorative: `aria-hidden="true" lang="en"` |
| R-5 | The infinite skills marquee could only be paused with a mouse (WCAG 2.2.2) | CSS had only `.marquee:hover` | Visible, translated "Pause animation" button (`aria-pressed`), plus pause on focus |
| R-6 | CSS and JS cached for 7 days without versioning, so a redeploy shows stale styles | `.htaccess` ExpiresByType + unversioned URLs | `build.py` adds `?v=<sha256[:8]>` of style.css + main.js |
| R-7 | `curl --ssl` silently falls back to plain FTP | curl man page: `--ssl` means "try" | `--ssl-reqd` |
| R-8 | Tests A-08, A-12 and A-14 checked less than their names claimed | Read the code: A-08 never used its loop variable | A-08 checks 7 keys and that the translations differ; A-14 checks the home links; A-12 checks only real `Header` lines and fails on `style=` |
| R-12, R-13 | Theme toggle state not announced; counters read "0" to screen readers | Code reading of `main.js` (`sync()`, `el.textContent = '0'`) | `aria-pressed`; real number in a visually-hidden span |
| R-14 | `String.replace('{name}', name)` treats `$&` specially | MDN `String.prototype.replace` special replacement patterns | `split/join` |
| R-15, R-16, R-18, R-21, R-22, R-24 | mailto length; non-https URLs; stale pages; retired `interest-cohort`; "010" index; test-server path guard | Code reading | All fixed as suggested |
| R-10, R-11 | Docs referenced files that did not exist yet, and were outdated (inline bootstraps, sizes, test ids) | `ls docs/`, file sizes | Docs written and updated |
| R-2 | InfinityFree serves a JS challenge and sets a `__test` cookie, so "no cookies" and "works without JS" are false on the live site | **Confirmed:** the deployed B-10 run received a page without `<main>` (the challenge). Locally the site works without JS | Privacy statement corrected in 3 languages and in T2; no-JS support recorded as a hosting limitation in `docs/06-launch.md` |

### Corrected (the suggestion was partly wrong; I applied a modified version)

| ID | Suggestion | Why it was not fully right | What I did instead |
|---|---|---|---|
| R-1 | Remove HSTS or set `max-age=300`, because HTTPS "may not be active yet" | I checked: InfinityFree's SSL page says *"Free subdomains … are automatically protected by a system-wide certificate"*. The live site loads over HTTPS with a valid certificate, so the lockout risk is lower than the reviewer assumed. The underlying concern (I don't control renewal) is still valid | Kept HSTS but lowered it from 1 year to `max-age=86400` (1 day), with no `includeSubDomains`/`preload` |
| R-9 | "The saved evidence shows B-11 FAIL because the URL filter is racy" | The evidence file was saved by a run **before** the filter existed (stale evidence), so that was not the cause | Still switched to `m.location().url`, which is more robust, and re-ran: B-11 passes |

### Rejected

| ID | Suggestion | Reason |
|---|---|---|
| R-23 | Follow `prefers-color-scheme: light` when no theme is saved | Dark-first is a deliberate design decision (see the initial prompt and wireframes). The site has a visible, persistent toggle, and both themes pass the contrast checks. Following the OS setting would change the first impression for most visitors on light-mode laptops |
| R-19 | Remove `render_root` / `render_404` wrappers; generate the language list in JS from `site.json` | These functions match the component diagram in `docs/diagrams/component-diagram.mmd`, which keeps design and code traceable. The language list changes only if a new language is added, and that already needs new JSON, templates and tests |
| R-17 | Move the activity/hobby icon ids into `site.json` | Low value: those keys are fixed content. A new key raises a clear `KeyError` with the key name at build time, before anything is deployed |

Partly done: from R-20 (CSS duplication) I removed the redundant `.hobby { text-align:left }`. Converting the colours to RGB tokens is postponed; it is cosmetic.

### My own findings (not from the agent)

- The footer said "Hand-built with Python, HTML, CSS and JavaScript". That is a **false claim** for a vibe-coded site. It now says "Built with an AI coding assistant (Claude Code), reviewed by me" in all three languages.
- The "PyTorch" tag on the Deep Learning project could not be verified from the repository, so it was replaced with "NumPy".
