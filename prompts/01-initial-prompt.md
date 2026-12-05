# Initial code-generation prompt (exact text sent to the coding agent)

Tool: Claude Code (desktop app), sub-agent `general-purpose`, model Claude Opus 5.5 · Date: 2026-12-05

---

You are generating the FIRST VERSION (v0.1) of a personal website for a KBTU student. Work only inside the repository folder given below. Read these files first — they are the requirements and design you must follow:

- `docs/01-requirements.md` (FR-01..FR-13, NFR-01..NFR-08, US/AC)
- `docs/02-privacy-ethics.md` (what may and may not be published)
- `docs/03-design.md` (architecture, language switching, decisions D-01..D-05)
- `docs/diagrams/component-diagram.mmd` (file/function structure to implement)
- `docs/diagrams/wireframe-desktop.svg`, `docs/diagrams/wireframe-mobile.svg`

## Repository map to create

```
src/content/site.json      language-independent data (links, repos, email parts, page ids)
src/content/en.json        all English text
src/content/ru.json        all Russian text (same keys)
src/content/kk.json        all Kazakh text (same keys)
src/templates.py           HTML templates as Python functions, everything escaped with html.escape
src/build.py               builds site/{kk,ru,en}/*.html, site/index.html, site/404.html, site/sitemap.xml; fails if key sets differ
site/assets/css/style.css  hand-written CSS, design tokens, light/dark, mobile-first
site/assets/js/main.js     vanilla JS, progressive enhancement
site/assets/img/favicon.svg
site/.htaccess, site/robots.txt
```

## Constraints

- Python 3 standard library only. No npm packages, no CSS framework, no CDN, no web fonts, no external requests at runtime (privacy + CSP).
- Semantic HTML5: header/nav/main/footer, one h1 per page, skip link, `aria-current`, `alt` text, labels for form fields.
- `<html lang="kk|ru|en">`, `<meta charset="utf-8">`, per-language `<title>` and meta description, `hreflang` alternates + x-default.
- Language switcher (ҚАЗ / РУС / ENG) on every page linking to the SAME page in the other language; JS saves choice to localStorage `lang`. Root `index.html` redirects using saved choice → navigator.languages → en; shows 3 links without JS.
- Contact form: name, email, message; client-side validation with localized messages from the JSON; on success open `mailto:` with prefilled subject/body. Never use innerHTML with user input. E-mail address assembled in JS from `user` + `domain` parts and never written as plain text in the HTML; GitHub/LinkedIn links must work without JS.
- Make it look beautiful and alive, not "cardboard": dark-first elegant design with a light theme toggle, animated aurora/gradient background on a canvas, scroll-reveal animations (IntersectionObserver), subtle card tilt/glow on hover, animated stat counters, smooth page-load fade, a timeline for education/experience. All decorative motion must stop under `prefers-reduced-motion: reduce`.
- Responsive 320–1920 px; mobile menu button with aria-expanded, Esc closes.
- Do NOT invent facts. Use ONLY the content below. Do NOT publish grades/GPA, phone, address.

## Content (truthful facts provided by the owner)

- Name: Sagat Alikhan Askhatuly (display: Alikhan Sagat; KK: Сағат Әлихан Асхатұлы; RU: Сагат Алихан Асхатулы).
- KBTU (Kazakh-British Technical University), Information Systems, English-taught programme, 3rd year, enrolled 2024, state scholarship (government grant).
- Previous school: specialized school "Daryn" (KK «Дарын» мамандандырылған мектебі), graduated with a gold medal ("Altyn Belgi").
- Completed subjects (describe each in one accurate sentence): Information and Communication Technologies; Discrete Structures; Algorithms and Data Structures; Databases; Statistics; Introduction to Machine Learning; Object-Oriented Programming and Design; Web Development. In progress (label as in progress): Deep Learning; Software Engineering.
- Since November 2026: intern at the French construction company Kimanage as Business Analyst & AI Engineer — interested in applying data analytics and AI to practical problems, including construction.
- Professional interests: machine learning, deep learning, forecasting, computer vision.
- Skills: Python, SQL, JavaScript; PyTorch, TensorFlow, scikit-learn, CatBoost, LightGBM; Django, PostgreSQL, Docker, Supabase.
- Projects (link to public repos):
  - Qadam AI — demand forecasting and inventory planning assistant for small and medium businesses — https://github.com/Alihansagat/Qadam-AI
  - Tanda — matching CVs with job vacancies — https://github.com/Alihansagat/Tanda
  - AVALAND — interactive platform for learning programming (map-game; 15 languages, 120 lessons, 88 tasks in Python, JavaScript and SQL) — https://github.com/Alihansagat/avaland
  - Near — mobile application — https://github.com/Alihansagat/Near
  - Deep Learning coursework — MLP and CNN models trained on Fashion-MNIST and CIFAR-10 — https://github.com/Alihansagat/Deep-Learning
- Activities: Vice-President of the student club Big City Lights at KBTU; helps organize events including KBTU CUP; volunteers at university events.
- Achievements: 2018 — presented a Mars Rover project at the competition "First Steps Toward Great Inventions"; gold medal at school; state scholarship at KBTU.
- Summer 2026: Work and Travel programme in the USA.
- Hobbies (confirmed by owner): building own AI/tech projects and figuring out how AI systems work; travelling; learning languages.
- Languages: Kazakh (native), Russian (fluent), English (upper-intermediate), Chinese (beginner, learning).
- Links: GitHub https://github.com/Alihansagat · LinkedIn https://www.linkedin.com/in/alikhan-sagat-56522a3a1 · e-mail parts: user `alihansagat005`, domain `gmail.com`.
- Plans (draft, owner will confirm): finish the BSc in Information Systems at KBTU (expected 2028); grow as an ML/AI engineer focused on forecasting and computer vision; bring AI into real industries such as construction through the Kimanage internship; reach advanced English and keep learning Chinese; consider a master's degree in AI/data science.

## Done when

`python3 src/build.py` runs without errors and produces all pages; every page opens from `file://` or a local server with working navigation and language switching. Report the list of files created and anything you were unsure about.
