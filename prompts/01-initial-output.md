# First usable output (v0.1) — agent report, verbatim summary

Tool: Claude Code, sub-agent `general-purpose` (Claude Opus 5.5) · 2026-12-05 · 36 tool calls, ~25 min.
Input: `prompts/01-initial-prompt.md`. Output: commit tagged `v0.1` (all files under `src/` and `site/`).

Agent's own report (key points):
- `python3 src/build.py` runs cleanly and writes 22 files (18 language pages, root `index.html`, `404.html`, `sitemap.xml`, `robots.txt`). `tests/check_site.py` 14/14; `tests/browser.mjs` 10/11 (B-11 failed only because test B-09 intentionally requests a 404, which Chrome logs as a console error).
- No inline scripts or style attributes → CSP is `'self'` only, no hashes.
- Without JS, content and navigation remain visible; contact form hidden with a note; e-mail parts stored in `data-eu`/`data-ed` and joined only by JS.
- Language buttons show ҚАЗ/РУС/ENG with full language names for screen readers (axe fix).

Agent's list of uncertainties (each handled in iteration 2, see `docs/05-ai-workflow.md`):
1. `base_url` placeholder `https://example.com` must be set before deployment.
2. 404 page uses root-absolute links (works on server, not on `file://`).
3. B-11 failure is a test artefact.
4. "Heart Disease Prediction" listed in T2 but not in content.
5. AVALAND "15 languages" ambiguous (human vs programming languages).
6. Near has only "mobile application" as description.
7. KK/RU translation of the competition name is the agent's own.
8. Daryn graduation year not given.
9. Plans were presented as facts although marked as draft.
10. Subject descriptions, project tags, language-level dots (5/4/3/1) and "Organizing team" label were invented wording → need owner review.
11. KK/RU texts need native proofreading.
