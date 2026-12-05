"""HTML templates for the personal website of Alikhan Sagat.

Every function returns an HTML string. Every value that comes from the content
JSON files is passed through ``e()`` (``html.escape``) before it is inserted, so
the content files can never inject markup. No inline <script> or style=""
attributes are produced (the CSP in site/.htaccess forbids them).

``ctx`` is a dict built by ``build.py``:
    lang      current language code ("kk" | "ru" | "en")
    page      current page id ("home", "education", ...)
    t         content dict for the current language
    site      language-independent data (site.json)
    contents  {lang: content dict} for all languages (used by the switcher)
"""
from __future__ import annotations

from html import escape


def e(value) -> str:
    """Escape any value for safe use in HTML text and attribute values."""
    return escape(str(value), quote=True)


# --------------------------------------------------------------------------
# Icons: simple stroke icons drawn for this project (24x24 grid).
# --------------------------------------------------------------------------
ICONS = {
    "home": '<path d="M3 11.5 12 4l9 7.5"/><path d="M5.5 10v9.5h13V10"/><path d="M10 19.5v-5h4v5"/>',
    "education": '<path d="M2.5 9 12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v5c0 1.4 2.5 3 5.5 3s5.5-1.6 5.5-3v-5"/><path d="M21.5 9v5"/>',
    "code": '<path d="m8 7-5 5 5 5"/><path d="m16 7 5 5-5 5"/><path d="m13.5 4-3 16"/>',
    "spark": '<path d="M12 3v4"/><path d="M12 17v4"/><path d="M3 12h4"/><path d="M17 12h4"/><path d="m6 6 2.5 2.5"/><path d="m15.5 15.5 2.5 2.5"/><path d="m18 6-2.5 2.5"/><path d="M8.5 15.5 6 18"/><circle cx="12" cy="12" r="2.2"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/>',
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "external": '<path d="M14 4h6v6"/><path d="M20 4 11 13"/><path d="M18 14v4.5a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 4 18.5v-11A1.5 1.5 0 0 1 5.5 6H10"/>',
    "repo": '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5z"/><path d="M5 19.5A1.5 1.5 0 0 0 6.5 21H19v-3"/><path d="m10 8-2 2 2 2"/><path d="m14 8 2 2-2 2"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5A1.5 1.5 0 0 1 10 4h4a1.5 1.5 0 0 1 1.5 1.5V7"/><path d="M3 12.5h18"/>',
    "copy": '<rect x="8.5" y="8.5" width="12" height="12" rx="2"/><path d="M15.5 8.5V5a1.5 1.5 0 0 0-1.5-1.5H5A1.5 1.5 0 0 0 3.5 5v9A1.5 1.5 0 0 0 5 15.5h3.5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2"/><path d="M12 19.5v2"/><path d="M2.5 12h2"/><path d="M19.5 12h2"/><path d="m5.3 5.3 1.4 1.4"/><path d="m17.3 17.3 1.4 1.4"/><path d="m18.7 5.3-1.4 1.4"/><path d="m6.7 17.3-1.4 1.4"/>',
    "moon": '<path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/>',
    "users": '<circle cx="9" cy="8.5" r="3.5"/><path d="M2.5 20c.6-3.4 3.2-5.5 6.5-5.5s5.9 2.1 6.5 5.5"/><path d="M16 5.2a3.5 3.5 0 0 1 0 6.6"/><path d="M18.5 14.8c1.6.8 2.7 2.6 3 5.2"/>',
    "trophy": '<path d="M7.5 4h9v5a4.5 4.5 0 0 1-9 0z"/><path d="M7.5 6H4.5v1.5A3 3 0 0 0 7.5 10.5"/><path d="M16.5 6h3v1.5a3 3 0 0 1-3 3"/><path d="M12 13.5V17"/><path d="M8.5 20.5h7l-.8-3.5H9.3z"/>',
    "heart": '<path d="M12 20s-7.5-4.4-7.5-10A4.3 4.3 0 0 1 12 7.3 4.3 4.3 0 0 1 19.5 10c0 5.6-7.5 10-7.5 10z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.6 3.7 5.6 3.7 9S14.5 18.4 12 21c-2.5-2.6-3.7-5.6-3.7-9S9.5 5.6 12 3z"/>',
    "chat": '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 4v-4h0A1.5 1.5 0 0 1 4 14.5z"/><path d="M8 9h8"/><path d="M8 12h5"/>',
    "cpu": '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9.5 3v3.5"/><path d="M14.5 3v3.5"/><path d="M9.5 17.5V21"/><path d="M14.5 17.5V21"/><path d="M3 9.5h3.5"/><path d="M3 14.5h3.5"/><path d="M17.5 9.5H21"/><path d="M17.5 14.5H21"/>',
    "plane": '<path d="M10.5 13.5 3 11l1.5-1.5 8 .5 4.5-4.5a2 2 0 0 1 3 3L15.5 13l.5 8-1.5 1.5-2.5-7.5-3.5 3.5V21L7 19.5l-1.5-1.5L3.5 17H6z"/>',
    "send": '<path d="M21 3 10 14"/><path d="m21 3-6.5 18-4.5-7-7-4.5z"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.2 7.5 9.5 4.4-1.3 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    "flag": '<path d="M5 21V4"/><path d="M5 4.5h11l-2 4 2 4H5"/>',
    "book": '<path d="M12 6.5C10 5 7.5 4.5 3.5 4.5v14c4 0 6.5.5 8.5 2 2-1.5 4.5-2 8.5-2v-14c-4 0-6.5.5-8.5 2z"/><path d="M12 6.5v14"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "up": '<path d="M12 19V5"/><path d="m6 11 6-6 6 6"/>',
}


def icon(name: str, cls: str = "icon") -> str:
    return (
        f'<svg class="{e(cls)}" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false" '
        f'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        f'{ICONS[name]}</svg>'
    )


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------
def page_file(site: dict, page_id: str) -> str:
    for p in site["pages"]:
        if p["id"] == page_id:
            return p["file"]
    raise KeyError(page_id)


def page_url(site: dict, lang: str, page_id: str) -> str:
    """Absolute URL of a page (used for canonical, hreflang and sitemap)."""
    base = site["base_url"].rstrip("/")
    f = page_file(site, page_id)
    return f"{base}/{lang}/" if f == "index.html" else f"{base}/{lang}/{f}"


def ext_link(ctx: dict, url: str, inner: str, cls: str = "") -> str:
    """External link: new tab, rel=noopener noreferrer, announced to screen readers."""
    c = f' class="{e(cls)}"' if cls else ""
    return (
        f'<a{c} href="{e(url)}" target="_blank" rel="noopener noreferrer">{inner}'
        f'<span class="visually-hidden"> {e(ctx["t"]["common"]["new_tab"])}</span></a>'
    )


def section(sid: str, title: str, body: str, lead: str = "", cls: str = "") -> str:
    lead_html = f'<p class="section-lead">{e(lead)}</p>' if lead else ""
    return (
        f'<section class="section {e(cls)}" aria-labelledby="{e(sid)}"><div class="container">'
        f'<header class="section-head reveal"><h2 id="{e(sid)}">{e(title)}</h2>{lead_html}</header>'
        f"{body}</div></section>"
    )


def page_hero(ctx: dict, h1: str, lead: str) -> str:
    return (
        '<section class="page-hero"><div class="container">'
        f'<p class="eyebrow reveal" aria-hidden="true" lang="en">~/{e(ctx["page"])}</p>'
        f'<h1 class="page-title reveal">{e(h1)}</h1>'
        f'<p class="lead reveal">{e(lead)}</p>'
        "</div></section>"
    )


def chips(items, cls: str = "chips") -> str:
    return f'<ul class="{e(cls)}">' + "".join(f'<li class="chip">{e(i)}</li>' for i in items) + "</ul>"


def timeline(items) -> str:
    lis = "".join(
        '<li class="timeline-item reveal">'
        f'<p class="timeline-when">{e(i["when"])}</p>'
        f'<div class="timeline-card card"><h3>{e(i["title"])}</h3><p>{e(i["text"])}</p></div>'
        "</li>"
        for i in items
    )
    return f'<ol class="timeline">{lis}</ol>'


def facts(items) -> str:
    rows = "".join(f'<div class="fact"><dt>{e(i["label"])}</dt><dd>{e(i["value"])}</dd></div>' for i in items)
    return f'<dl class="facts">{rows}</dl>'


# --------------------------------------------------------------------------
# Document shell
# --------------------------------------------------------------------------
ASSET_VERSION = "dev"  # set by build.py to a content hash of style.css + main.js (cache busting)


def document(*, lang: str, title: str, description: str, assets: str, head_links: str,
             body: str, data_page: str, og_locale: str, og_url: str) -> str:
    return f"""<!doctype html>
<html lang="{e(lang)}" class="no-js" data-theme="dark" data-page="{e(data_page)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#08070f">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:locale" content="{e(og_locale)}">
<meta property="og:url" content="{e(og_url)}">
{head_links}
<link rel="icon" href="{e(assets)}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{e(assets)}assets/css/style.css?v={ASSET_VERSION}">
<script src="{e(assets)}assets/js/main.js?v={ASSET_VERSION}"></script>
</head>
<body>
{body}
</body>
</html>
"""


def backdrop() -> str:
    """Decorative background layers (canvas aurora is drawn by main.js)."""
    return (
        '<div class="backdrop" aria-hidden="true"><canvas id="aurora" class="aurora"></canvas>'
        '<div class="backdrop-grid"></div><div class="backdrop-noise"></div></div>'
    )


def layout(ctx: dict, body: str) -> str:
    """Full HTML page for a language page: head + header + main + footer."""
    t, site, lang, page = ctx["t"], ctx["site"], ctx["lang"], ctx["page"]
    p = t["pages"][page]
    links = [f'<link rel="canonical" href="{e(page_url(site, lang, page))}">']
    for code in site["languages"]:
        links.append(f'<link rel="alternate" hreflang="{e(code)}" href="{e(page_url(site, code, page))}">')
    links.append(f'<link rel="alternate" hreflang="x-default" href="{e(site["base_url"].rstrip("/") + "/")}">')
    inner = (
        f'<a class="skip-link" href="#main">{e(t["common"]["skip"])}</a>'
        + backdrop()
        + header(ctx)
        + f'<main id="main" tabindex="-1">{body}</main>'
        + footer(ctx)
    )
    return document(
        lang=lang, title=p["title"], description=p["description"], assets="../",
        head_links="\n".join(links), body=inner, data_page=page,
        og_locale=t["meta"]["og_locale"], og_url=page_url(site, lang, page),
    )


def lang_switcher(ctx: dict, cls: str = "lang-switch", tag: str = "nav") -> str:
    """Links to the SAME page in every language; current language is marked."""
    site, page = ctx["site"], ctx["page"]
    f = page_file(site, page)
    items = []
    for code in site["languages"]:
        m = ctx["contents"][code]["meta"]
        current = ' aria-current="true"' if code == ctx["lang"] else ""
        items.append(
            f'<li><a class="lang-link" href="../{e(code)}/{e(f)}" hreflang="{e(code)}" lang="{e(code)}" '
            f'data-lang="{e(code)}"{current}><span aria-hidden="true">{e(m["label"])}</span>'
            f'<span class="visually-hidden">{e(m["name"])}</span></a></li>'
        )
    role = "" if tag == "nav" else ' role="group"'
    return f'<{tag} class="{e(cls)}"{role} aria-label="{e(ctx["t"]["common"]["lang_label"])}"><ul>{"".join(items)}</ul></{tag}>'


def nav_items(ctx: dict, link_cls: str) -> str:
    t, site = ctx["t"], ctx["site"]
    out = []
    for p in site["pages"]:
        cur = ' aria-current="page"' if p["id"] == ctx["page"] else ""
        out.append(
            f'<li><a class="{e(link_cls)}" href="{e(p["file"])}"{cur}>'
            f'{icon(p["icon"], "icon nav-icon")}<span>{e(t["nav"][p["id"]])}</span></a></li>'
        )
    return "".join(out)


def brand(ctx: dict) -> str:
    t = ctx["t"]
    return (
        '<a class="brand" href="index.html">'
        '<span class="brand-mark" aria-hidden="true">AS</span>'
        f'<span class="brand-name">{e(t["person"]["display_name"])}</span>'
        f'<span class="visually-hidden"> — {e(t["common"]["home_aria"])}</span></a>'
    )


def header(ctx: dict) -> str:
    c = ctx["t"]["common"]
    return (
        '<header class="site-header" id="top"><div class="container header-inner">'
        + brand(ctx)
        + f'<nav class="site-nav" id="site-nav" aria-label="{e(c["nav_label"])}">'
        + f'<ul class="nav-list">{nav_items(ctx, "nav-link")}</ul></nav>'
        + '<div class="header-actions">'
        + lang_switcher(ctx)
        + f'<button class="icon-btn theme-toggle" type="button" aria-pressed="false" aria-label="{e(c["theme_label"])}">'
        + icon("sun", "icon icon-sun") + icon("moon", "icon icon-moon") + "</button>"
        + f'<button class="icon-btn menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" '
        + f'aria-label="{e(c["menu_open"])}" data-label-open="{e(c["menu_open"])}" data-label-close="{e(c["menu_close"])}">'
        + '<span class="burger" aria-hidden="true"><span></span><span></span><span></span></span></button>'
        + "</div></div></header>"
    )


def footer(ctx: dict) -> str:
    t, site = ctx["t"], ctx["site"]
    c = t["common"]
    links = site["links"]
    social = (
        "<li>" + ext_link(ctx, links["github"], icon("repo") + "<span>GitHub</span>", "footer-link") + "</li>"
        + "<li>" + ext_link(ctx, links["linkedin"], icon("briefcase") + "<span>LinkedIn</span>", "footer-link") + "</li>"
        + f'<li><a class="footer-link" href="contact.html#privacy">{icon("shield")}<span>{e(c["privacy"])}</span></a></li>'
    )
    return (
        '<footer class="site-footer"><div class="container footer-grid">'
        f'<div class="footer-about">{brand(ctx)}<p>{e(c["footer_tagline"])}</p>'
        f'<p class="footer-made">{e(c["footer_made"])}</p></div>'
        f'<nav class="footer-nav" aria-label="{e(c["footer_nav_label"])}"><h2 class="footer-title">{e(c["footer_pages_title"])}</h2>'
        f'<ul>{nav_items(ctx, "footer-link")}</ul></nav>'
        f'<div class="footer-social"><h2 class="footer-title">{e(c["footer_links_title"])}</h2><ul>{social}</ul>'
        f'{lang_switcher(ctx, "lang-switch lang-switch-footer", "div")}</div>'
        "</div>"
        '<div class="container footer-bottom">'
        f'<p>© {e(site["copyright_year"])} {e(t["person"]["full_name"])}</p>'
        f'<a class="footer-link to-top" href="#top">{icon("up")}<span>{e(c["back_to_top"])}</span></a>'
        "</div></footer>"
    )


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def monogram(photo: str = "", alt: str = "") -> str:
    """Home hero visual: animated orbit rings (decorative SVG) around the portrait photo."""
    img = (f'<img class="hero-photo" src="{e(photo)}" alt="{e(alt)}" width="400" height="400" decoding="async">' if photo else "")
    return """<div class="hero-visual reveal"><div class="orb-glow" aria-hidden="true"></div>
<svg class="monogram" viewBox="0 0 400 400" width="400" height="400" focusable="false" aria-hidden="true">
<defs>
<linearGradient id="mono-grad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" class="stop-a"/><stop offset=".5" class="stop-b"/><stop offset="1" class="stop-c"/></linearGradient>
<radialGradient id="core-grad" cx=".35" cy=".3" r=".9"><stop offset="0" class="stop-core-a"/><stop offset="1" class="stop-core-b"/></radialGradient>
</defs>
<g class="ring ring-1"><circle cx="200" cy="200" r="182"/></g>
<g class="ring ring-2"><circle cx="200" cy="200" r="142"/></g>
<g class="ring ring-3"><circle cx="200" cy="200" r="104"/></g>
<g class="orbiter orbiter-1"><circle cx="382" cy="200" r="6"/></g>
<g class="orbiter orbiter-2"><circle cx="200" cy="58" r="5"/></g>
<g class="orbiter orbiter-3"><circle cx="96" cy="200" r="4"/></g>
""" + ("" if photo else '<circle class="core" cx="200" cy="200" r="74"/>\n<text class="mono-text" x="200" y="203" text-anchor="middle" dominant-baseline="middle">AS</text>\n') + "</svg>" + img + "</div>"


def page_home(ctx: dict) -> str:
    t, site = ctx["t"], ctx["site"]
    p = t["pages"]["home"]
    name = t["person"]["display_name"]

    hero = (
        '<section class="hero"><div class="container hero-grid"><div class="hero-text">'
        f'<p class="eyebrow reveal">{e(p["eyebrow"])}</p>'
        f'<h1 class="hero-title reveal"><span class="gradient-text">{e(name)}</span></h1>'
        f'<p class="hero-sub reveal">{e(p["subtitle"])}</p>'
        f'<p class="hero-role reveal"><span class="pulse-dot" aria-hidden="true"></span>{e(p["role"])}</p>'
        f'<p class="hero-intro reveal">{e(p["intro"])}</p>'
        '<div class="cta-row reveal">'
        f'<a class="btn btn-primary" href="projects.html">{e(p["cta_primary"])}{icon("arrow")}</a>'
        f'<a class="btn btn-ghost" href="contact.html">{icon("mail")}{e(p["cta_secondary"])}</a>'
        "</div></div>" + monogram("../" + site["photo"] if site.get("photo") else "", t["person"]["photo_alt"]) + "</div></section>"
    )

    stats_vals = ctx["stats"]
    stats = "".join(
        f'<li class="stat card reveal"><span class="stat-num" aria-hidden="true" data-count="{e(v)}">{e(v)}</span><span class="visually-hidden">{e(v)}</span>'
        f'<span class="stat-label">{e(p["stats"][k])}</span></li>'
        for k, v in stats_vals
    )
    stats_html = (
        '<section class="section section-tight" aria-labelledby="stats-title"><div class="container">'
        f'<h2 id="stats-title" class="visually-hidden">{e(p["stats_title"])}</h2>'
        f'<ul class="stats">{stats}</ul></div></section>'
    )

    now_items = "".join(f"<li>{icon('check', 'icon now-icon')}<span>{e(i)}</span></li>" for i in p["now"])
    now_html = (
        '<section class="section section-tight" aria-label="' + e(p["now_title"]) + '"><div class="container split">'
        f'<div class="card now-card reveal"><h2 class="card-heading">{icon("clock")}{e(p["now_title"])}</h2>'
        f'<ul class="now-list">{now_items}</ul></div>'
        f'<div class="card interests-card reveal"><h2 class="card-heading">{icon("heart")}{e(p["interests_title"])}</h2>'
        f'{chips(p["interests"], "chips chips-lg")}</div>'
        "</div></section>"
    )

    cards = []
    for i, pg in enumerate(site["pages"][1:], start=1):
        cards.append(
            f'<li class="reveal"><a class="card card-link tilt" href="{e(pg["file"])}">'
            f'<span class="card-index" aria-hidden="true">{i:02d}</span>'
            f'<span class="card-icon">{icon(pg["icon"])}</span>'
            f'<h3>{e(t["nav"][pg["id"]])}</h3><p>{e(p["explore"][pg["id"]])}</p>'
            f'<span class="card-cta">{e(p["explore_cta"])}{icon("arrow")}</span></a></li>'
        )
    explore = section("explore-title", p["explore_title"], f'<ul class="explore-grid">{"".join(cards)}</ul>', p["explore_lead"])

    all_skills = [s for group in site["skills"].values() for s in group]
    real = "".join(f'<li class="chip chip-skill">{e(s)}</li>' for s in all_skills)
    dup = "".join(f'<li class="chip chip-skill" aria-hidden="true">{e(s)}</li>' for s in all_skills * 3)
    skills = (
        '<section class="section marquee-section" aria-labelledby="skills-title">'
        f'<div class="container marquee-head"><h2 id="skills-title" class="section-kicker reveal">{e(p["skills_title"])}</h2>'
        f'<button class="marquee-toggle js-only" type="button" aria-pressed="false" data-label-pause="{e(t["common"]["anim_pause"])}" data-label-play="{e(t["common"]["anim_play"])}">{e(t["common"]["anim_pause"])}</button></div>'
        f'<div class="marquee"><ul class="marquee-track">{real}{dup}</ul></div></section>'
    )
    return hero + stats_html + now_html + explore + skills


def page_education(ctx: dict) -> str:
    t, site = ctx["t"], ctx["site"]
    p = t["pages"]["education"]
    cards = (
        '<div class="edu-grid">'
        f'<article class="card edu-card tilt reveal"><span class="card-icon">{icon("education")}</span>'
        f'<h2>{e(p["kbtu_title"])}</h2>{facts(p["kbtu_facts"])}</article>'
        f'<article class="card edu-card tilt reveal"><span class="card-icon">{icon("book")}</span>'
        f'<p class="card-kicker">{e(p["school_title"])}</p><h2>{e(p["school_name"])}</h2>{facts(p["school_facts"])}</article>'
        "</div>"
    )
    edu = f'<section class="section section-first"><div class="container">{cards}</div></section>'
    tl = section("timeline-title", p["timeline_title"], timeline(p["timeline"]))

    subj = []
    for s in site["subjects"]:
        info = p["subjects"][s["id"]]
        done = s["status"] == "done"
        badge = (
            f'<span class="badge badge-done">{icon("check", "icon badge-icon")}{e(p["status_done"])}</span>'
            if done else
            f'<span class="badge badge-progress"><span class="pulse-dot" aria-hidden="true"></span>{e(p["status_progress"])}</span>'
        )
        subj.append(
            f'<li class="reveal"><article class="card subject tilt{"" if done else " subject-progress"}">'
            f'{badge}<h3>{e(info["name"])}</h3><p>{e(info["desc"])}</p></article></li>'
        )
    subjects = section("subjects-title", p["subjects_title"], f'<ul class="subject-grid">{"".join(subj)}</ul>', p["subjects_lead"])
    return page_hero(ctx, p["h1"], p["lead"]) + edu + tl + subjects


def page_projects(ctx: dict) -> str:
    t, site = ctx["t"], ctx["site"]
    p = t["pages"]["projects"]
    cards = []
    for i, pr in enumerate(site["projects"], start=1):
        info = p["items"][pr["id"]]
        link = ext_link(
            ctx, pr["repo"],
            f'{icon("repo")}<span>{e(p["view_repo"])}</span><span class="visually-hidden">: {e(info["name"])}</span>{icon("external", "icon icon-sm")}',
            "btn btn-small btn-ghost",
        )
        cards.append(
            f'<li class="reveal"><article class="card project tilt">'
            f'<div class="project-top"><span class="card-index" aria-hidden="true">{i:02d}</span>{chips(info["tags"], "chips chips-sm")}</div>'
            f'<h2 class="project-title">{e(info["name"])}</h2><p>{e(info["summary"])}</p>'
            f'<div class="project-actions">{link}</div></article></li>'
        )
    projects = f'<section class="section section-first"><div class="container"><ul class="project-grid">{"".join(cards)}</ul></div></section>'

    groups = []
    group_icons = {"languages": "code", "ml": "cpu", "web": "repo", "frontend": "globe", "tools": "briefcase"}
    for gid, items in site["skills"].items():
        groups.append(
            f'<li class="reveal"><div class="card skill-group tilt"><span class="card-icon">{icon(group_icons.get(gid, "code"))}</span>'
            f'<h3>{e(p["skill_groups"][gid])}</h3>{chips(items)}</div></li>'
        )
    skills = section("skills-title", p["skills_title"], f'<ul class="skill-grid">{"".join(groups)}</ul>', p["skills_lead"])

    cta = (
        '<section class="section" aria-labelledby="gh-title"><div class="container">'
        '<div class="cta-band card reveal"><div>'
        f'<h2 id="gh-title">{e(p["github_title"])}</h2><p>{e(p["github_text"])}</p></div>'
        + ext_link(ctx, site["links"]["github"], f'{icon("repo")}<span>{e(p["github_button"])}</span>', "btn btn-primary")
        + "</div></div></section>"
    )
    return page_hero(ctx, p["h1"], p["lead"]) + projects + skills + cta


def page_activities(ctx: dict) -> str:
    t = ctx["t"]
    p = t["pages"]["activities"]
    extra_icons = {"club": "users", "kbtucup": "flag", "volunteer": "heart", "wat": "plane"}
    extra = "".join(
        f'<li class="reveal"><article class="card activity tilt"><span class="card-icon">{icon(extra_icons[k])}</span>'
        f'<p class="card-kicker">{e(v["meta"])}</p><h3>{e(v["title"])}</h3><p>{e(v["text"])}</p></article></li>'
        for k, v in p["extra"].items()
    )
    extra_html = section("extra-title", p["extra_title"], f'<ul class="activity-grid">{extra}</ul>', cls="section-first")
    ach = section("achievements-title", p["achievements_title"], timeline(p["achievements"]))
    hobby_icons = {"build": "cpu", "travel": "globe", "languages": "chat"}
    hobbies = "".join(
        f'<li class="reveal"><article class="card hobby tilt"><span class="card-icon card-icon-lg">{icon(hobby_icons[k])}</span>'
        f'<h3>{e(v["title"])}</h3><p>{e(v["text"])}</p></article></li>'
        for k, v in p["hobbies"].items()
    )
    hob = section("hobbies-title", p["hobbies_title"], f'<ul class="hobby-grid">{hobbies}</ul>')
    return page_hero(ctx, p["h1"], p["lead"]) + extra_html + ach + hob


def page_plans(ctx: dict) -> str:
    t, site = ctx["t"], ctx["site"]
    p = t["pages"]["plans"]
    road = section("roadmap-title", p["roadmap_title"], timeline(p["roadmap"]), cls="section-first")
    langs = []
    for sl in site["spoken_languages"]:
        info = p["languages"][sl["id"]]
        dots = "".join(f'<span class="dot{" dot-on" if i < sl["dots"] else ""}"></span>' for i in range(5))
        langs.append(
            f'<li class="reveal"><div class="card lang-card tilt"><h3>{e(info["name"])}</h3>'
            f'<p class="lang-level">{e(info["level"])}</p><span class="dots" aria-hidden="true">{dots}</span></div></li>'
        )
    lang_html = section("languages-title", p["languages_title"], f'<ul class="lang-grid">{"".join(langs)}</ul>', p["languages_lead"])
    cta = (
        '<section class="section" aria-labelledby="closing-title"><div class="container">'
        '<div class="cta-band card reveal"><div>'
        f'<h2 id="closing-title">{e(p["closing_title"])}</h2><p>{e(p["closing_text"])}</p></div>'
        f'<a class="btn btn-primary" href="contact.html">{icon("send")}<span>{e(p["closing_cta"])}</span></a>'
        "</div></div></section>"
    )
    return page_hero(ctx, p["h1"], p["lead"]) + road + lang_html + cta


def page_contact(ctx: dict) -> str:
    t, site = ctx["t"], ctx["site"]
    p = t["pages"]["contact"]
    links, mail = site["links"], site["email_parts"]

    gh = ext_link(
        ctx, links["github"],
        f'<span class="card-icon">{icon("repo")}</span><span class="contact-name">GitHub</span>'
        f'<span class="contact-text">{e(p["github_text"])}</span>',
        "card contact-card tilt",
    )
    li = ext_link(
        ctx, links["linkedin"],
        f'<span class="card-icon">{icon("briefcase")}</span><span class="contact-name">LinkedIn</span>'
        f'<span class="contact-text">{e(p["linkedin_text"])}</span>',
        "card contact-card tilt",
    )
    email_card = (
        '<div class="card contact-card contact-email tilt">'
        f'<span class="card-icon">{icon("mail")}</span><span class="contact-name">{e(p["email_label"])}</span>'
        f'<span class="contact-text js-only"><a class="email-link js-email" href="#contact-form" '
        f'data-eu="{e(mail["user"])}" data-ed="{e(mail["domain"])}">{e(p["email_text"])}</a></span>'
        f'<span class="contact-text no-js-only">{e(p["email_nojs"])}</span>'
        f'<span class="copy-row js-only"><button class="btn btn-small btn-ghost js-copy" type="button" '
        f'data-copied="{e(p["copied"])}" data-failed="{e(p["copy_failed"])}">{icon("copy")}<span>{e(p["copy"])}</span></button>'
        '<span class="copy-status" role="status" aria-live="polite"></span></span>'
        "</div>"
    )
    links_html = section(
        "links-title", p["links_title"],
        f'<ul class="contact-grid"><li class="reveal">{gh}</li><li class="reveal">{li}</li><li class="reveal">{email_card}</li></ul>',
        cls="section-first",
    )

    err = p["errors"]
    form = (
        f'<form class="contact-form card reveal js-only" id="contact-form" method="post" action="#" novalidate '
        f'data-msg-name-required="{e(err["name_required"])}" data-msg-name-short="{e(err["name_short"])}" '
        f'data-msg-email-required="{e(err["email_required"])}" data-msg-email-invalid="{e(err["email_invalid"])}" '
        f'data-msg-message-required="{e(err["message_required"])}" data-msg-message-short="{e(err["message_short"])}" '
        f'data-msg-summary="{e(err["summary"])}" data-msg-success="{e(p["success"])}" '
        f'data-mail-subject="{e(p["mail_subject"])}" data-mail-from="{e(p["mail_from"])}">'
        f'<h2 id="form-title" class="card-heading">{icon("send")}{e(p["form_title"])}</h2>'
        f'<p class="form-lead">{e(p["form_lead"])}</p>'
        f'<p class="form-note">{e(p["required_note"])}</p>'
        '<div class="field">'
        f'<label for="cf-name">{e(p["name_label"])}</label>'
        '<input id="cf-name" name="name" type="text" autocomplete="name" required minlength="2" maxlength="100" aria-describedby="cf-name-error">'
        '<p class="field-error" id="cf-name-error"></p></div>'
        '<div class="field">'
        f'<label for="cf-email">{e(p["email_field_label"])}</label>'
        '<input id="cf-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="254" aria-describedby="cf-email-error">'
        '<p class="field-error" id="cf-email-error"></p></div>'
        '<div class="field">'
        f'<label for="cf-message">{e(p["message_label"])}</label>'
        '<textarea id="cf-message" name="message" rows="6" required minlength="10" maxlength="1000" aria-describedby="cf-message-error"></textarea>'
        '<p class="field-error" id="cf-message-error"></p></div>'
        f'<button class="btn btn-primary btn-submit" type="submit">{icon("send")}<span>{e(p["submit"])}</span></button>'
        '<p class="form-status" role="status" aria-live="polite"></p>'
        "</form>"
        f'<p class="card notice no-js-only">{e(p["form_nojs"])}</p>'
    )
    privacy = (
        '<aside class="card privacy-card reveal" id="privacy" aria-labelledby="privacy-title">'
        f'<h2 id="privacy-title" class="card-heading">{icon("shield")}{e(p["privacy_title"])}</h2>'
        '<ul class="privacy-list">' + "".join(f"<li>{e(x)}</li>" for x in p["privacy"]) + "</ul></aside>"
    )
    form_html = (
        '<section class="section" aria-labelledby="form-title"><div class="container contact-layout">'
        f'<div>{form}</div>{privacy}</div></section>'
    )
    return page_hero(ctx, p["h1"], p["lead"]) + links_html + form_html


PAGE_RENDERERS = {
    "home": page_home,
    "education": page_education,
    "projects": page_projects,
    "activities": page_activities,
    "plans": page_plans,
    "contact": page_contact,
}


# --------------------------------------------------------------------------
# Root language entry page and trilingual 404
# --------------------------------------------------------------------------
def page_root(site: dict, contents: dict) -> str:
    base = site["base_url"].rstrip("/")
    links = [f'<link rel="canonical" href="{e(base + "/")}">']
    for code in site["languages"]:
        links.append(f'<link rel="alternate" hreflang="{e(code)}" href="{e(page_url(site, code, "home"))}">')
    links.append(f'<link rel="alternate" hreflang="x-default" href="{e(base + "/")}">')
    en = contents["en"]
    cards = []
    for code in site["languages"]:
        c = contents[code]
        cards.append(
            f'<li><a class="card lang-choice tilt lang-link" href="{e(code)}/index.html" hreflang="{e(code)}" lang="{e(code)}" data-lang="{e(code)}">'
            f'<span class="lang-choice-label">{e(c["meta"]["label"])}</span>'
            f'<span class="lang-choice-name">{e(c["meta"]["name"])}</span>'
            f'<span class="lang-choice-text">{e(c["person"]["display_name"])} — {e(c["root"]["tagline"])}</span>'
            f'<span class="card-cta">{e(c["root"]["choose"])}{icon("arrow")}</span></a></li>'
        )
    choose = " · ".join(
        f'<span lang="{e(code)}">{e(contents[code]["root"]["choose"])}</span>' for code in site["languages"]
    )
    body = (
        f'<a class="skip-link" href="#main">{e(en["common"]["skip"])}</a>'
        + backdrop()
        + '<main id="main" class="root-main" tabindex="-1"><div class="container root-inner">'
        + '<span class="brand-mark brand-mark-lg" aria-hidden="true">AS</span>'
        + f'<h1 class="root-title"><span class="gradient-text">{e(en["person"]["display_name"])}</span></h1>'
        + f'<p class="root-choose">{choose}</p>'
        + f'<ul class="root-grid">{"".join(cards)}</ul>'
        + "</div></main>"
    )
    title = f'{en["person"]["display_name"]} — ' + " · ".join(contents[c]["meta"]["name"] for c in site["languages"])
    return document(
        lang="en", title=title, description=en["pages"]["home"]["description"], assets="",
        head_links="\n".join(links), body=body, data_page="root", og_locale=en["meta"]["og_locale"], og_url=base + "/",
    )


def page_404(site: dict, contents: dict) -> str:
    """Trilingual 404. Uses root-absolute URLs because the server shows it at any path."""
    blocks = []
    for code in site["languages"]:
        nf = contents[code]["notfound"]
        blocks.append(
            f'<section class="card nf-block reveal" lang="{e(code)}">'
            f'<p class="card-kicker">{e(contents[code]["meta"]["name"])}</p>'
            f'<h2>{e(nf["title"])}</h2><p>{e(nf["text"])}</p>'
            f'<a class="btn btn-ghost" href="/{e(code)}/index.html" hreflang="{e(code)}" data-lang="{e(code)}">{e(nf["home"])}{icon("arrow")}</a>'
            "</section>"
        )
    en = contents["en"]
    body = (
        f'<a class="skip-link" href="#main">{e(en["common"]["skip"])}</a>'
        + backdrop()
        + '<main id="main" class="root-main" tabindex="-1"><div class="container root-inner">'
        + '<a class="brand-mark brand-mark-lg" href="/"><span aria-hidden="true">AS</span>'
        + f'<span class="visually-hidden">{e(en["common"]["home_aria"])}</span></a>'
        + '<h1 class="nf-code"><span class="gradient-text">404</span></h1>'
        + f'<div class="nf-grid">{"".join(blocks)}</div>'
        + "</div></main>"
    )
    title = "404 — " + " · ".join(contents[c]["notfound"]["title"] for c in site["languages"])
    return document(
        lang="en", title=title, description=en["notfound"]["text"], assets="/",
        head_links='<meta name="robots" content="noindex">', body=body, data_page="404",
        og_locale=en["meta"]["og_locale"], og_url=site["base_url"].rstrip("/") + "/404.html",
    )
