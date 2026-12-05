# T1 · Requirements baseline and Agile plan

Project: **Vibe-coded personal website of Alikhan Sagat** (TSIS #01, Software Engineering, KBTU)
Author: Sagat Alikhan Askhatuly · Version: 1.0 · Date: 2026-12-05

## 1. Vision

A fast, original, trilingual (Kazakh / Russian / English) personal website that presents my
education at KBTU, my previous school, completed subjects, projects, interests, activities and
future plans, so that a teacher, recruiter or teammate can understand who I am in under a minute
and contact me without me exposing unnecessary personal data.

## 2. Target audience and user goals

| Audience | What they want | Success signal |
|---|---|---|
| Course teacher / TA | Verify the required content and the engineering evidence | Finds every required section from the home page in ≤ 2 clicks |
| Recruiters / internship mentors (e.g. AI, data roles) | Skills, projects, experience, a way to contact | Opens a project repository or LinkedIn |
| Classmates and club members | What I work on, how to reach me | Uses the contact form or e-mail link |
| Kazakh-, Russian- or English-speaking visitors | Read everything in their own language | Switches language from any page without losing place |

## 3. Scope

**In scope**
- 6 content pages × 3 languages (Home, Education, Projects, Activities, Plans, Contact) + language
  entry page + 404 page.
- Static HTML/CSS/JS generated from per-language JSON content by a small Python build script.
- Client-side contact form that validates input and opens the visitor's mail client (no server storage).
- Light/dark theme, scroll and hover animations that respect `prefers-reduced-motion`.
- Deployment on InfinityFree free hosting with a free subdomain over HTTPS.

**Out of scope / exclusions**
- Authentication and private areas (the optional login is deliberately not built — no private content is published, so there is nothing to protect; a cosmetic login would earn no credit).
- Blog/CMS, comments, analytics, cookies, server-side database.
- Grades/GPA, phone number, home address, ID numbers, documents, photos of other people.
- Paid hosting, paid domain, paid AI subscriptions.

## 4. Constraints

- C-01 Free InfinityFree hosting (static files + PHP, no outgoing mail from PHP on free plan, file-count and inode limits, no SSH).
- C-02 No paid domain or subscription.
- C-03 Content must be truthful; the author is responsible for every claim and line of code.
- C-04 Deadline: 2026-12-06 23:59.
- C-05 Must work on current Chrome, Safari, Firefox, Edge; desktop and mobile (≥ 320 px wide).

## 5. Risks

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | Machine-translated Kazakh text is unnatural or wrong | M | H | Author (native Kazakh speaker) proofreads every string; terminology glossary |
| R-02 | AI generates fabricated achievements | M | H | Content lives in JSON written from the author's CV; review checklist; no generated claims |
| R-03 | Oversharing personal data | M | H | Privacy classification table (T2); no grades/phone/address |
| R-04 | InfinityFree HTTPS / caching issues | M | M | Test deployed URL in every language; relative links; no server code needed |
| R-05 | Deadline pressure | H | M | Small prioritized backlog, MoSCoW, two iterations |
| R-06 | Third-party CDN unavailability or tracking | L | M | No runtime CDN: no external JS/CSS/fonts; system font stack |

## 6. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The Home page shows a short introduction (name, programme, current role) and a clearly visible language selector. | Must |
| FR-02 | The site provides complete KK, RU and EN versions of every page, navigation label, button, validation message and page metadata (title, description). | Must |
| FR-03 | From any page the visitor can switch language and lands on the **same page** in the chosen language. | Must |
| FR-04 | The Education page presents KBTU, the major (Information Systems), year of study, and the previous school. | Must |
| FR-05 | The Education page lists completed subjects with accurate one-sentence descriptions; ongoing subjects are marked as "in progress". | Must |
| FR-06 | The Projects page shows projects and skills, linking only to public repositories that are safe to publish. | Must |
| FR-07 | The Activities page shows hobbies, achievements and extracurricular activities. | Must |
| FR-08 | The Plans page presents future study and career plans. | Must |
| FR-09 | The Contact page provides professional links (GitHub, LinkedIn, e-mail) and a short privacy statement. | Must |
| FR-10 | The contact form validates name, e-mail and message on the client, shows localized error messages, and opens a pre-filled e-mail without storing data on a server. | Should |
| FR-11 | The root URL sends the visitor to their preferred language (saved choice → browser language → English) and still works without JavaScript. | Should |
| FR-12 | The visitor can toggle light/dark theme; the choice persists in `localStorage`. | Could |
| FR-13 | Unknown URLs show a trilingual 404 page with a link back home. | Should |

## 7. Non-functional requirements

| ID | Category | Requirement | Measure |
|---|---|---|---|
| NFR-01 | Responsiveness | Layout works from 320 px to 1920 px without horizontal scrolling; navigation collapses to a menu on small screens. | Manual check at 375, 768, 1440 px; automated screenshot test |
| NFR-02 | Usability | Every required section reachable from Home in ≤ 2 clicks; current page and language are highlighted. | Navigation test |
| NFR-03 | Accessibility | WCAG 2.1 AA intent: semantic landmarks, skip link, `alt` text, visible focus, contrast ≥ 4.5:1, keyboard-operable menu and form, `prefers-reduced-motion` honoured. | axe-core: 0 serious/critical violations |
| NFR-04 | Privacy | No grades, phone, address, IDs or tracking; no cookies; no third-party requests at runtime. | Automated grep + network check |
| NFR-05 | Security | HTTPS only; Content-Security-Policy and other security headers; no secrets in repository; form input never inserted as HTML. | Header check, `git grep` for secrets |
| NFR-06 | Performance | Each page < 150 KB total transfer, no render-blocking third-party resources; Lighthouse performance ≥ 90 on desktop. | Size check script, Lighthouse |
| NFR-07 | Maintainability | Content separated from presentation (JSON per language + templates); one build command; all languages share identical key sets (checked automatically). | `python3 tests/check_site.py` |
| NFR-08 | Internationalization | UTF-8 everywhere; correct `lang` attribute (`kk`, `ru`, `en`) and `hreflang` alternates; Kazakh letters (ә ғ қ ң ө ұ ү һ і) render correctly. | Automated + visual check on deployed site |

## 8. User stories and acceptance criteria

**US-01** — As a *visitor*, I want to understand who Alikhan is from the home page, so that I can decide whether to read further.
- **AC-01** Given I open the Home page, When it loads, Then I see the name, "Information Systems, KBTU, 3rd year", the current internship and a call to action within the first screen (desktop and mobile).
- **AC-02** Given I am on the Home page, When I look at the header, Then I see a language selector labelled ҚАЗ / РУС / ENG.

**US-02** — As a *Kazakh, Russian or English speaker*, I want to switch language anywhere, so that I can read everything in my language without getting lost.
- **AC-03** Given I am on any page in any language, When I choose another language, Then the same page opens in that language with translated navigation, content, buttons and `<title>`.
- **AC-04** Given I chose a language before, When I open the root URL again, Then I am taken to that language.
- **AC-05** Given any page, When I inspect the markup, Then `<html lang>` matches the language and `hreflang` links point to the other two versions.

**US-03** — As a *teacher*, I want to see education and completed subjects, so that I can check required content.
- **AC-06** Given I open Education, When the page loads, Then it shows KBTU, Information Systems, year of study, previous school and a list of subjects with descriptions, with in-progress subjects labelled.

**US-04** — As a *recruiter*, I want to see projects and skills with safe links, so that I can evaluate experience.
- **AC-07** Given I open Projects, When I click a project link, Then a public GitHub repository opens in a new tab with `rel="noopener"`, and no link points to a private or broken resource.

**US-05** — As a *visitor*, I want to contact Alikhan safely, so that I can propose an opportunity.
- **AC-08** Given I submit the contact form with an empty field or invalid e-mail, When I press Send, Then I see a localized error next to the field and focus moves to the first invalid field.
- **AC-09** Given I submit valid data, When I press Send, Then my mail client opens with subject and body pre-filled, and nothing is sent to any server.
- **AC-10** Given I open Contact, When I read the page, Then I see GitHub, LinkedIn and e-mail links and a privacy statement explaining that no data is stored.

**US-06** — As a *mobile user*, I want the site to work on my phone, so that I can browse comfortably.
- **AC-11** Given a 375 px wide screen, When I open any page, Then there is no horizontal scrolling and the menu opens with a button that announces its state (`aria-expanded`).

**US-07** — As a *keyboard or screen-reader user*, I want accessible navigation, so that I can use the site without a mouse.
- **AC-12** Given I press Tab on any page, When focus moves, Then a "Skip to content" link appears first and every interactive element has a visible focus ring.
- **AC-13** Given motion sensitivity (`prefers-reduced-motion: reduce`), When I browse, Then decorative animations are disabled.

**US-08** — As a *visitor who mistypes a URL*, I want a helpful error page, so that I am not stuck.
- **AC-14** Given a non-existent URL, When I open it, Then I see a 404 page in three languages with links to the three home pages.

## 9. Prioritized backlog (MoSCoW) and iterations

| # | Backlog item | Linked | Priority | Iteration |
|---|---|---|---|---|
| B-01 | Requirements, privacy review, content inventory | T1, T2 | Must | 1 |
| B-02 | Sitemap, wireframes, UML, architecture | T3 | Must | 1 |
| B-03 | JSON content (EN) + build script + templates (first AI-generated version) | FR-01..09, NFR-07 | Must | 1 |
| B-04 | RU and KK translations, language switcher, root redirect | FR-02, FR-03, FR-11 | Must | 1–2 |
| B-05 | Responsive layout and mobile menu | NFR-01, AC-11 | Must | 2 |
| B-06 | Accessibility pass (skip link, focus, contrast, reduced motion) | NFR-03 | Must | 2 |
| B-07 | Contact form with localized validation | FR-10 | Should | 2 |
| B-08 | Animations (reveal, aurora background, cursor glow, counters), theme toggle | FR-12 | Could | 2 |
| B-09 | Automated checks, agentic review, fixes | T6, T7 | Must | 2 |
| B-10 | Security headers, 404, sitemap.xml, robots.txt | NFR-05, FR-13 | Should | 2 |
| B-11 | Deployment to InfinityFree, deployed-site tests, release tag | T8 | Must | 3 |
| B-12 | Photo of the author (with alt text) — done in iteration 3 | FR-01 | Could | 3 |

### Iteration log

| Iteration | Dates | Goal | Outcome / what changed |
|---|---|---|---|
| 1 | 2026-12-05 | Requirements, design, first AI-generated version | Requirements and design baselined; v0.1 generated from the initial prompt (see `prompts/`). Content corrected against my CV: school name fixed to "Daryn", hobbies restricted to confirmed ones, GPAs removed from content (privacy rule). |
| 2 | 2026-12-05/06 | Quality: full KK/RU, accessibility, animations, tests, review | Project texts rewritten from READMEs; agentic review (24 findings: 18 accepted, 1 partly done, 2 corrected, 3 rejected); tests strengthened to 14 static + 12 browser checks; false "hand-built" claim removed. Details: `docs/04-testing.md`, `docs/05-ai-workflow.md`. |
| 3 | 2026-12-06 | Launch | Deployed to https://alikhansagat.free.nf (tag `v0.2` prototype, `v1.0` release); deployed tests revealed the host's JS challenge/cookie → privacy text corrected; portrait photo added (cropped, metadata removed, alt text in 3 languages) as release `v1.1`. See `docs/06-launch.md`. |

### Teacher supervision checkpoints

| Checkpoint | Evidence prepared | Teacher feedback (to be filled in by the student) | Change made |
|---|---|---|---|
| #01 Requirements approval | This document, `docs/02-privacy-ethics.md` | | |
| #02 Design approval | `docs/03-design.md`, `docs/diagrams/` | | |
| #03 Prototype review | Tag `v0.1`, local build | | |
| #04 Quality review | `docs/04-testing.md`, agentic review | | |
| #05 Launch review | Public URL, `docs/06-launch.md` | | |
