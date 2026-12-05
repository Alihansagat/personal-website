<div class="cover">

# 03 · AI Evidence

**TSIS #01 — Sagat Alikhan Askhatuly · Software Engineering, KBTU**

**Vibe-coding platform:** Claude Code (Anthropic), desktop app · **Model:** Claude Opus 5.5

**Period:** 5–6 December 2026 · **Exchanges:** 10 (planning, requirements/design, implementation, deployment ×2, review, iteration 2, testing/debugging/refactoring, student review ×2)

</div>

## AI-use record summary

| # | Phase | Tool & date | Prompt summary | Output used | Problems found | Changes / verification |
|---|---|---|---|---|---|---|
| E-1 | Planning | Claude Code, 05.12 | Do TSIS, ask questions | Task breakdown, list of required facts | — | Checked against the PDF |
| E-2 | Requirements & design | Claude Code, 05.12 | CV facts + design wish | T1–T3 docs, UML, tests | Contradictory school, guessed hobbies | Clarified by me; GPAs omitted |
| E-3 | Implementation | Sub-agent, 05.12 | `01-initial-prompt.md` | v0.1 site | Generic/invented wording | Fixed in E-7 |
| E-4 | Deployment | Claude Code, 05.12 | "Registered" | Dashboard check | CAPTCHA | Solved by me |
| E-5 | Deployment | Claude Code + Chrome, 05.12 | "Make it nice in Chrome" | Hosting account | Ambiguous prompt | Account verified |
| E-6 | Review | Sub-agent, 05.12 | `02-review-prompt.md` | 24 findings | R-1, R-9 partly wrong | 18 accepted, 2 corrected, 3 rejected, 1 partly done |
| E-7 | Iteration 2 | Claude Code, 05.12 | v0.1 report | README-based texts, repo, `v0.2` | Unverifiable tag | Replaced |
| E-8 | Test/debug/refactor | Claude Code, 06.12 | Review report | Fixes, tests, docs | Test defects, host JS challenge | 14/14, 11/11, 11/12 |
| E-9 | Student review | Claude Code + Chrome, 06.12 | Photo, name «Алихан», add SafeDeal & parking project | Portrait, fixes, 2 projects, `v1.1` | Bystanders/badge in photo; wrong Kazakh spelling | Cropped; fixed; redeployed and retested |
| E-10 | Student review | Claude Code + gh, 06.12 | "More languages — check GitHub and CV" | 5 skill groups, 9 languages, `v1.2` | Generated languages in GitHub stats | Excluded; redeployed and retested |

Verification sources: the repository history (`git log`), `docs/04-testing.md`, `docs/evidence/`, the live site.
The full verbatim exchanges follow.
