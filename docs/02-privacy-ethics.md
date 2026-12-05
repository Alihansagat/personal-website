# T2 · Content, privacy and ethical review

## 1. Content inventory (all three languages)

Source of all text: my own CV and the facts I provided; translations produced with AI assistance
and proofread by me. Every page exists in `kk`, `ru` and `en`; the build fails if a key is
missing in any language (`src/build.py` + `tests/check_site.py`, test A-01).

| Page | Content items | Source | Owner | KK | RU | EN |
|---|---|---|---|---|---|---|
| Home | Name, programme, year, internship, short intro, key stats, CTA | Author's CV | Alikhan Sagat | ✓ | ✓ | ✓ |
| Education | KBTU, Information Systems (English-taught), 3rd year (enrolled 2024), state scholarship, Daryn specialized school (gold medal), 10 subjects with descriptions | Author / KBTU curriculum | Alikhan Sagat | ✓ | ✓ | ✓ |
| Projects | Qadam AI, Tanda, AVALAND, Near, SafeDeal (team project of 3 students), parking occupancy detection (Deep Learning course project; public CNRPark+EXT data, ODbL, credited in its repository), Deep Learning coursework (MLP/CNN on Fashion-MNIST, CIFAR-10); skills list. Descriptions taken from each repository README | Author's public GitHub repositories | Alikhan Sagat | ✓ | ✓ | ✓ |
| Activities | Big City Lights club (vice-president), KBTU CUP organization, volunteering, Mars Rover project 2018, Work and Travel USA 2026, hobbies | Author | Alikhan Sagat | ✓ | ✓ | ✓ |
| Plans | Internship at Kimanage, career direction (ML / AI engineering), study plans, languages | Author | Alikhan Sagat | ✓ | ✓ | ✓ |
| Contact | GitHub, LinkedIn, e-mail, contact form, privacy statement | Author | Alikhan Sagat | ✓ | ✓ | ✓ |
| 404 | Trilingual error message | Author | Alikhan Sagat | ✓ | ✓ | ✓ |

### Media and external items

| Item | Type | Source | Owner / licence |
|---|---|---|---|
| Logo mark "AS" + favicon | SVG, drawn in code | Created for this project | Alikhan Sagat, MIT |
| Section icons | Inline SVG paths written for this project (simple strokes) | Created for this project | Alikhan Sagat, MIT |
| Background "aurora" effect | CSS gradients + JS canvas | Created for this project | Alikhan Sagat, MIT |
| Portrait photo `site/assets/img/alikhan.webp` (iteration 3) | WebP 400×400, 13 KB | Photo of the author supplied by the author (photographer: not credited in the source file); cropped to the author's head and shoulders so that **no other people and no event badge** (the original showed bystanders and a staff badge with another name) are visible; re-encoded, so no EXIF/GPS metadata | Alikhan Sagat |
| Fonts | System font stack (no font files shipped) | Operating system | n/a |
| Third-party libraries | **None** at runtime | — | — |
| Build tooling | Python 3 standard library only | Python Software Foundation | PSF licence |
| Test tooling (dev only, not deployed) | axe-core, puppeteer-core, marked, mermaid (installed in `tests/` via npm), Chrome headless | Deque / Google | MPL-2.0 / Apache-2.0 |

No certificates, diplomas or other documents are published. No photographs of other people are published
(bystanders were cropped out of the portrait), so no third-party consent is needed. Kimanage, KBTU, Big City Lights and KBTU CUP are mentioned only as
plain text facts, without logos.

## 2. Classification of personal details

| Detail | Class | Reason |
|---|---|---|
| Full name (Sagat Alikhan Askhatuly) | Public | Identity of the site owner |
| University, programme, year, state scholarship | Public | Required content |
| Previous school name and gold medal | Public | Required content; general achievement |
| Completed subjects (names + descriptions) | Public | Required content |
| **Grades / GPA per subject** | **Omitted** | Explicitly forbidden by the brief; private academic record |
| Internship company and role | Public | Professional information, already public on LinkedIn |
| Projects and public GitHub repositories | Public | Only public repositories are linked |
| Club role, volunteering, competitions | Public | Required content |
| Work and Travel USA (2026) | Public (summary only) | No employer, address or dates beyond the year |
| E-mail address | Public (obfuscated in HTML, assembled by JS) | Contact method; reduces scraping |
| GitHub, LinkedIn | Public | Professional links |
| Phone number | Omitted | Not needed; forbidden by the brief |
| Home address, city of residence, date of birth | Omitted | Not needed; forbidden |
| Student ID, IIN, passport, documents | Omitted | Private identifiers |
| Portrait photo | Public | Chosen by the author; cropped (no bystanders, no badge); EXIF stripped by re-encoding |
| Photos with other people | Omitted | Would require their permission |

## 3. Privacy and ethical risk assessment

| Risk | Description | Mitigation | Residual |
|---|---|---|---|
| Oversharing | Personal websites tend to accumulate details (grades, phone, exact location) that enable profiling or social engineering. | Classification table above; automated test A-09 greps the build for phone-number patterns, the plain e-mail address and the word "GPA". | Low |
| Copyright | Reusing images, icons or templates without a licence. | All visuals made in code for this project; no third-party runtime assets; licences listed above; `LICENSE` file. | Low |
| False claims | AI assistants may "improve" a CV by inventing awards or exaggerating roles. | Every claim comes from the author's own facts; the generated first version was diffed against the CV and uncertain claims were removed (e.g. an inferred hobby was replaced by hobbies the author confirmed). | Low |
| Bias in generated text | Generated text can be generic, overly self-promotional, or carry cultural bias in translation (e.g. Russian-centric phrasing in Kazakh). | Plain, factual tone; Kazakh text written natively, not word-for-word from Russian; author proofreads. | Medium (translation quality depends on proofreading) |
| Account security | Compromise of GitHub, hosting or e-mail accounts could deface the site or leak data. | 2FA on GitHub and e-mail; unique hosting password stored only in a password manager; no credentials in the repository or in submission files; FTP password typed only interactively. | Low |
| Contact abuse / spam | Publishing an e-mail invites spam. | E-mail assembled by JavaScript from parts; form uses `mailto:` so no server endpoint can be abused. | Low |

## 4. Contact method

The Contact page offers GitHub, LinkedIn and an e-mail address. The form does **not** send data to a
server: it validates input in the browser and opens the visitor's own mail client with a pre-filled
message. No phone number, messenger account or address is published.

## 5. Privacy statement (published on the Contact page, in three languages)

> This site itself sets no cookies and uses no analytics or third-party scripts. Your browser stores
> only your language and theme choice (`localStorage`). The contact form does not send data
> anywhere — it opens your own e-mail application. The free hosting provider InfinityFree runs a
> security check that requires JavaScript and sets one technical cookie (`__test`), and it may keep
> standard server logs.

(Updated in iteration 2 after the agentic review finding R-2 was verified on the deployed site.)
