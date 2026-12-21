#!/usr/bin/env python3
"""Builds the whole site. Run: python3 build_v2.py

Content (projects, certifications, stack, timeline, contact) lives in build.py and is
imported here so every fact keeps one source. This script writes every .html page,
sitemap.xml, robots.txt and .nojekyll into this folder. The one line to change when the
domain switches is ORIGIN below; canonical tags, Open Graph and Twitter URLs, the sitemap
and the robots file all derive from it. Internal links stay relative."""
import os, sys, json, html, datetime, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v1build", os.path.join(HERE, "build.py"))
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)

PROJECTS = v1.PROJECTS
DEMOS = getattr(v1, "DEMOS", [])
CERT_ROWS = v1.CERT_ROWS
STACK = v1.STACK
TIMELINE = v1.TIMELINE
# ---------------------------------------------------------------------------
# The one line to change when the domain switches. Everything else derives from it:
# canonical tags, Open Graph and Twitter URLs, the sitemap, the robots file.
# ---------------------------------------------------------------------------
ORIGIN = "https://engadhamtamer.github.io/adham-portfolio"


def url(path=""):
    return ORIGIN + "/" + path.lstrip("/") if path else ORIGIN + "/"
EMAIL = v1.EMAIL
PHONE_DISPLAY = v1.PHONE_DISPLAY
PHONE_HREF = v1.PHONE_HREF
GH = v1.GH
LI = v1.LI
IG = v1.IG
YT = v1.YT
APEX = v1.APEX
TITLE = v1.TITLE
# YT and IG are kept as constants but deliberately not surfaced anywhere on the site yet.

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' fill='%230B0A09'/%3E%3Ccircle cx='16' cy='16' r='5' fill='%23FF5A1F'/%3E%3C/svg%3E")

NAV = [("Work", "index.html#work"), ("Apex", "index.html#apex"),
       ("About", "index.html#about"), ("Contact", "index.html#contact")]


def head(title, desc, canonical="", body_class="", og_image="og-home.jpg", ld=None):
    canonical = canonical or url()
    ld_block = ('\n<script type="application/ld+json">'
                + json.dumps(ld, separators=(",", ":"), ensure_ascii=False)
                + "</script>") if ld else ""
    return f"""<!doctype html>
<html lang="en" class="{body_class}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#0B0A09">
<meta name="author" content="Adham Tamer">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Adham Tamer">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{url(og_image)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{url(og_image)}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="v2.css">{ld_block}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<canvas id="space" aria-hidden="true"></canvas>
<div class="veil" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>
<div class="cursor" aria-hidden="true"><i class="ring"></i><i class="dot"></i><em class="label"></em></div>
"""


def ld_person():
    return {
        "@type": "Person",
        "@id": url("#person"),
        "name": "Adham Tamer",
        "givenName": "Adham",
        "familyName": "Tamer",
        "jobTitle": TITLE,
        "description": "AI engineering student and Co-Founder and CTO at Apex Group, building machine learning systems that run outside a notebook: edge AI, computer vision and the ERP systems behind real businesses.",
        "url": url(),
        "image": url("adham-900.jpg"),
        "email": "mailto:" + EMAIL,
        "worksFor": {"@type": "Organization", "name": "Apex Group", "url": APEX},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "New Ismailia National University"},
        "address": {"@type": "PostalAddress", "addressLocality": "Ismailia", "addressCountry": "EG"},
        "sameAs": [LI, GH],
        "knowsAbout": ["Edge AI", "Computer vision", "Instance segmentation", "Sensor fusion",
                       "Reinforcement learning", "Robotics (ROS)",
                       "Retrieval-augmented generation", "Knowledge graphs", "ERP systems"],
        "award": "First place, CU-AI NEXUS 2026, Cairo University",
    }


def ld_home():
    return {
        "@context": "https://schema.org",
        "@graph": [
            ld_person(),
            {"@type": "WebSite", "@id": url("#website"), "url": url(),
             "name": "Adham Tamer", "inLanguage": "en",
             "publisher": {"@id": url("#person")}},
            {"@type": "ProfilePage", "@id": url("#page"), "url": url(),
             "name": "Adham Tamer, AI engineer",
             "isPartOf": {"@id": url("#website")},
             "about": {"@id": url("#person")},
             "mainEntity": {"@id": url("#person")}},
        ],
    }


def ld_case(p):
    node = {
        "@type": "CreativeWork",
        "@id": url(p["slug"] + ".html") + "#work",
        "name": p["title"],
        "description": p["tagline"],
        "url": url(p["slug"] + ".html"),
        "abstract": p["short"],
        "author": {"@type": "Person", "@id": url("#person"), "name": "Adham Tamer"},
        "creator": {"@id": url("#person")},
        "keywords": [s.strip() for s in p["stack"].split("·")],
        "isPartOf": {"@id": url("#website")},
    }
    repo = next((u for t, u in p["links"] if t == "GitHub"), None)
    if repo:
        node["codeRepository"] = repo
    return {
        "@context": "https://schema.org",
        "@graph": [
            ld_person(),
            node,
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Work", "item": url("index.html#work")},
                {"@type": "ListItem", "position": 2, "name": p["title"], "item": url(p["slug"] + ".html")},
            ]},
        ],
    }


def topnav():
    links = "".join(f'<a href="{h}" data-magnet>{t}</a>' for t, h in NAV)
    return f"""<header class="top" id="top">
  <a class="brand" href="index.html" aria-label="Adham Tamer, home"><i class="mark"></i><span>Adham Tamer</span></a>
  <nav>{links}</nav>
  <div class="top-end">
    <a class="hello" href="{LI}" target="_blank" rel="noopener" aria-label="Say hello to Adham on LinkedIn, opens in a new tab" data-magnet><i class="hello-dot" aria-hidden="true"></i>Say hello<span class="hello-arrow" aria-hidden="true">↗</span></a>
    <button class="cmd" type="button" aria-label="Open command palette" data-palette-open><span>Jump to</span><kbd>⌘K</kbd></button>
    <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu" data-menu-open><span class="mb-ico" aria-hidden="true"><i></i><i></i><i></i></span></button>
  </div>
</header>"""


def palette():
    items = "".join(
        f'<li><a href="{p["slug"]}.html" data-kind="project"><span class="n">{p["n"]}</span>'
        f'<span class="t">{p["title"]}</span><span class="m">{p["metric"]} · {p["metric_label"]}</span></a></li>'
        for p in PROJECTS) + "".join(
        f'<li><a href="{d["href"]}" target="_blank" rel="noopener" data-kind="link"><span class="n">{d["n"]}</span>'
        f'<span class="t">{d["title"]}</span><span class="m">{d["metric"]} · {d["metric_label"]}</span></a></li>'
        for d in DEMOS)
    secs = "".join(
        f'<li><a href="index.html#{sid}" data-kind="section"><span class="n">·</span>'
        f'<span class="t">{name}</span><span class="m">section</span></a></li>'
        for sid, name in [("work", "Selected work"), ("award", "Award"), ("apex", "Apex Group"),
                          ("about", "About and stack"), ("contact", "Contact")])
    return f"""<dialog class="palette" id="palette" aria-label="Command palette">
  <form method="dialog" class="palette-head"><input type="search" id="palette-input" placeholder="Jump to a project, a section, an email…" autocomplete="off" spellcheck="false"><kbd>esc</kbd></form>
  <ul class="palette-list" id="palette-list">{items}{secs}
    <li><a href="mailto:{EMAIL}" data-kind="link"><span class="n">·</span><span class="t">Email Adham</span><span class="m">{EMAIL}</span></a></li>
    <li><a href="{LI}" target="_blank" rel="noopener" data-kind="link"><span class="n">·</span><span class="t">Say hello on LinkedIn</span><span class="m">in/adhamtamer</span></a></li>
    <li><a href="{GH}" target="_blank" rel="noopener" data-kind="link"><span class="n">·</span><span class="t">GitHub</span><span class="m">EngAdhamTamer</span></a></li>
  </ul>
  <p class="palette-foot"><span>↑↓ to move</span><span>↵ to open</span><span>esc to close</span></p>
</dialog>"""


def menu():
    items = "".join(
        f'<a href="{h}"><span class="mt">{t}</span><span class="mn mono">{n}</span></a>'
        for (t, h), n in zip(NAV, ["01", "02", "03", "04"]))
    cases = "".join(
        f'<li><a href="{p["slug"]}.html"><span class="cn mono">{p["n"]}</span>{p["title"]}</a></li>'
        for p in PROJECTS)
    return f"""<dialog class="menu" id="menu" aria-label="Menu">
  <div class="menu-in">
    <div class="menu-top">
      <span class="mono">Index</span>
      <button class="menu-btn menu-btn-sheet" type="button" data-menu-close aria-label="Close menu" aria-expanded="true"><span class="mb-ico" aria-hidden="true"><i></i><i></i><i></i></span></button>
    </div>
    <nav class="menu-nav">{items}</nav>
    <div class="menu-cases">
      <p class="mono menu-lab">Case files</p>
      <ul>{cases}</ul>
    </div>
    <div class="menu-foot mono">
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="tel:{PHONE_HREF}">{PHONE_DISPLAY}</a>
      <a href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a>
    </div>
  </div>
</dialog>"""


def foot():
    return f"""<footer class="foot" id="foot">
  <div class="foot-inner">
    <p class="foot-big">Let's build something that has to work outside a notebook.</p>
    <div class="foot-links">
      <a href="mailto:{EMAIL}" data-magnet>{EMAIL}</a>
      <a href="tel:{PHONE_HREF}" data-magnet>{PHONE_DISPLAY}</a>
      <a href="{GH}" target="_blank" rel="noopener" data-magnet>GitHub</a>
      <a href="{LI}" target="_blank" rel="noopener" data-magnet>LinkedIn</a>
    </div>
    <p class="foot-fine mono">© 2026 Adham Tamer · Ismailia, Egypt · <span data-clock>--:--</span> local</p>
  </div>
</footer>
<script src="space.js" defer></script>
<script src="v2.js" defer></script>
</body>
</html>"""


def project_li(p):
    return f"""<li class="proj" data-proj>
  <a href="{p['slug']}.html" data-cursor="open" data-magnet>
    <span class="proj-n mono">{p['n']}</span>
    <span class="proj-body">
      <span class="proj-title">{p['title']}</span>
      <span class="proj-short">{p['short']}</span>
    </span>
    <span class="proj-metric"><b>{p['metric']}</b><span>{p['metric_label']}</span></span>
    <span class="proj-go" aria-hidden="true">→</span>
  </a>
</li>"""


def demo_li(d):
    return f"""<li class="proj" data-proj>
  <a href="{d['href']}" target="_blank" rel="noopener" data-cursor="open" data-magnet>
    <span class="proj-n mono">{d['n']}</span>
    <span class="proj-body">
      <span class="proj-title">{d['title']}</span>
      <span class="proj-short">{d['short']}</span>
    </span>
    <span class="proj-metric"><b>{d['metric']}</b><span>{d['metric_label']}</span></span>
    <span class="proj-go" aria-hidden="true">→</span>
  </a>
</li>"""


def featured():
    p = next(x for x in PROJECTS if x["slug"] == "ai-doctor-friend")
    pipe = "".join(
        f'<li><span class="n mono">{n}</span><b>{t}</b><span class="d">{d}</span></li>'
        for n, t, d in p["pipe"])
    return f"""<article class="feat" data-reveal>
  <div class="feat-main">
    <p class="feat-lab mono"><i class="dot"></i>Featured work</p>
    <h3 class="feat-title"><a href="{p['slug']}.html" data-cursor="open" data-magnet>{p['title']}</a></h3>
    <p class="feat-lede">{p['tagline']}</p>
    <dl class="feat-facts">
      <div><dt>1st place</dt><dd>CU-AI NEXUS 2026, Cairo University</dd></div>
      <div><dt>EGP 100,000</dt><dd>team prize</dd></div>
    </dl>
    <a class="feat-cta mono" href="{p['slug']}.html" data-magnet data-cursor="open">Open the case <span aria-hidden="true">→</span></a>
  </div>
  <div class="feat-side">
    <p class="feat-side-lab mono">Five steps, one consultation</p>
    <ol class="feat-pipe">{pipe}</ol>
    <p class="feat-side-note mono">Repository private. No screenshots here: the case is built from the repo.</p>
  </div>
</article>"""


def build_home():
    projects = "".join(project_li(p) for p in PROJECTS if p["slug"] != "ai-doctor-friend") + "".join(demo_li(d) for d in DEMOS)
    certs = "".join(
        f'<li class="certs-grp mono">{g}</li>' + "".join(
            f'<li><span class="c">{n}</span><span class="h">{h}</span><span class="d mono">{d}</span></li>'
            for n, h, d in rows)
        for g, rows in CERT_ROWS)
    stack = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in STACK)
    timeline = "".join(
        f'<li><span class="t mono">{w}</span><span class="r">{r}</span><span class="p">{pl}</span></li>'
        for w, r, pl in TIMELINE)

    return head("Adham Tamer · AI engineer", "Adham Tamer is an AI engineer building systems that run outside a notebook: edge AI, computer vision and ERP. Co-founder and CTO of Apex Group.",
                url(), og_image="og-home.jpg", ld=ld_home()) + topnav() + palette() + menu() + f"""
<main id="main">
  <section class="hero" id="hero" data-station="0">
    <p class="eyebrow mono"><span class="dot" aria-hidden="true"></span><span class="eb">AI engineer · Ismailia, Egypt</span></p>
    <h1 class="display" data-split>Adham<br>Tamer</h1>
    <p class="hero-sub">{html.escape(TITLE)}</p>
    <div class="hero-row">
      <div class="hero-main">
        <p class="lede"><span class="l-turn">Most models die in the notebook.</span><span class="l-proof"><em>Mine have to work:</em> a fire in a burning building, a script nobody has catalogued, a company that opens on Monday.</span></p>
        <dl class="facts mono">
          <div><dt>Now</dt><dd>Co-founder and CTO, Apex Group</dd></div>
          <div><dt>Studying</dt><dd>Engineer's degree in Artificial Intelligence, 2022–2027</dd></div>
        </dl>
      </div>
      <figure class="portrait">
        <picture>
          <source type="image/webp" srcset="adham-480.webp 480w, adham-900.webp 900w" sizes="(max-width:860px) 60vw, 26vw">
          <img src="adham-900.jpg" srcset="adham-480.jpg 480w, adham-900.jpg 900w" sizes="(max-width:860px) 60vw, 26vw" width="900" height="879" alt="Adham Tamer" fetchpriority="high" decoding="async">
        </picture>
      </figure>
    </div>
    <a class="scroll-cue mono" href="#work" data-magnet><span>Scroll into the work</span><i></i></a>
  </section>

  <section class="station" id="work" data-station="1">
    <div class="station-head">
      <span class="num mono">01</span>
      <h2>Selected work</h2>
      <p class="station-note mono">Ten systems. Each one runs somewhere real.</p>
    </div>
    {featured()}
    <p class="rest-lab mono">Nine more</p>
    <ul class="projects">{projects}</ul>
  </section>

  <section class="station award" id="award" data-station="2">
    <div class="award-inner">
      <p class="num mono">02</p>
      <p class="award-line">First place, <b>CU-AI NEXUS 2026</b>, Cairo University.</p>
      <p class="award-sub">EGP 100,000 team prize, with Dengineers: seven people from different universities. The team built AI Doctor Friend, the clinical co-pilot above.</p>
      <p class="award-sub award-tv">Egyptian television covered the win too: the team appeared on <bdi lang="ar" dir="rtl">القنال اليوم</bdi>, the Channel 4 programme, to talk about AI Doctor Friend and the prize.</p>
      <p class="award-fine mono">1,033 students · 217 teams · 36 universities · 40 judges</p>
    </div>
  </section>

  <section class="station apex" id="apex" data-station="3">
    <div class="apex-head">
      <p class="num mono">03</p>
      <h2>Apex Group</h2>
      <p class="apex-lede">The other half of the work: a company that ships business systems. I co-founded it in June 2026 and lead the technical side.</p>
    </div>
    <div class="apex-grid">
      <article><span class="mono">01</span><h3>Business systems</h3><p>ERP implementation, customisation, migration and support, mostly Odoo, mapped to how the company actually works.</p></article>
      <article><span class="mono">02</span><h3>Business advisory</h3><p>Financial and management consulting, operational review, audit support and feasibility studies.</p></article>
      <article><span class="mono">03</span><h3>Web and digital</h3><p>Company sites, e-commerce, landing pages and search, built to be maintained rather than relaunched.</p></article>
      <article><span class="mono">04</span><h3>Cloud and infrastructure</h3><p>Hosting, server setup, migrations and the boring availability work that nobody notices until it fails.</p></article>
    </div>
    <p class="apex-sectors mono">Construction · Transport · Trading · Warehousing · Accounting · Manufacturing · Retail · Healthcare</p>
    <a class="apex-link" href="{APEX}" target="_blank" rel="noopener" data-magnet><span>apexerp.dev</span><i>↗</i></a>
  </section>

  <section class="station about" id="about" data-station="4">
    <div class="station-head">
      <span class="num mono">04</span>
      <h2>How I got here</h2>
    </div>
    <figure class="about-portrait">
      <picture>
        <source type="image/webp" srcset="adham-480.webp 480w, adham-900.webp 900w" sizes="74vw">
        <img src="adham-900.jpg" srcset="adham-480.jpg 480w, adham-900.jpg 900w" sizes="74vw"
             width="900" height="854" alt="Adham Tamer" loading="lazy" decoding="async">
      </picture>
    </figure>
    <ol class="timeline">{timeline}</ol>
    <div class="two-col">
      <div>
        <h3 class="mini">Stack</h3>
        <dl class="stack">{stack}</dl>
      </div>
      <div>
        <h3 class="mini">Certifications</h3>
        <ul class="certs">{certs}</ul>
      </div>
    </div>
  </section>

  <section class="station contact" id="contact" data-station="5">
    <p class="num mono">05</p>
    <h2 class="contact-big">The work is the argument.<br>The rest is a conversation.</h2>
    <p class="contact-kick mono">Start a conversation</p>
    <a class="contact-li" href="{LI}" target="_blank" rel="noopener" data-magnet data-cursor="open">LinkedIn<span class="ca" aria-hidden="true">↗</span></a>
    <a class="contact-mail" href="mailto:{EMAIL}" data-magnet data-cursor="mail">{EMAIL}</a>
    <p class="contact-fine mono">{PHONE_DISPLAY} · Ismailia, Egypt · <span data-clock>--:--</span> local</p>
  </section>
</main>
""" + foot()


def build_case(p, prev, nxt):
    secs = ""
    for num, title, body in p["sections"]:
        if body == "PIPE":
            body = '<div class="pipe">' + "".join(
                f'<div><span class="n mono">{n}</span><div><b>{t}</b><span>{d}</span></div></div>'
                for n, t, d in p["pipe"]) + "</div>"
        secs += f"""
    <section class="case-body">
      <div class="side"><span class="mono num">{num}</span><h3>{title}</h3></div>
      <div class="main">{body}</div>
    </section>"""

    metrics = '<div class="metrics">' + "".join(
        f"<div><b>{v}</b><span>{l}</span></div>" for v, l in p["metrics"]) + "</div>" if p["metrics"] else ""
    meta_links = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in p["links"]) or "Code private"

    return head(f"{p['title']} · Adham Tamer", p["short"], url(p['slug'] + ".html"), "case",
                og_image=f"og-{p['slug']}.jpg", ld=ld_case(p)) + topnav() + palette() + menu() + f"""
<main id="main">
  <article class="case">
    <header class="case-head">
      <a class="back mono" href="index.html#work" data-magnet>← All work</a>
      <p class="case-kicker mono">Project {p['n']} / {len(PROJECTS):02d}</p>
      <h1 class="display case-title" data-split>{p['title']}</h1>
      <p class="case-lede">{p['tagline']}</p>
      <div class="case-meta">
        <div><span class="k mono">Role</span><span class="v">{p['role']}</span></div>
        <div><span class="k mono">Year</span><span class="v">{p['year']}</span></div>
        <div><span class="k mono">Stack</span><span class="v">{p['stack']}</span></div>
        <div><span class="k mono">Links</span><span class="v">{meta_links}</span></div>
      </div>
      {metrics}
    </header>
    {secs}
    <nav class="pager">
      <a class="prev" href="{prev['slug']}.html" data-magnet><span class="k mono">← Previous</span><span class="t">{prev['title']}</span></a>
      <a class="next" href="{nxt['slug']}.html" data-magnet><span class="k mono">Next →</span><span class="t">{nxt['title']}</span></a>
    </nav>
  </article>
</main>
""" + foot()


def build_404():
    return head("Not found · Adham Tamer", "That page does not exist.", url("404.html"), "case") + topnav() + palette() + menu() + f"""
<main id="main"><article class="case"><header class="case-head">
<p class="case-kicker mono">404</p>
<h1 class="display case-title">Off the map</h1>
<p class="case-lede">This page does not exist, or it moved.</p>
<p><a class="btn" href="index.html" data-magnet>Back to the site</a></p>
</header></article></main>
""" + foot()


def main():
    pages = [("index.html", build_home())]
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        pages.append((f"{p['slug']}.html", build_case(p, PROJECTS[(i - 1) % n], PROJECTS[(i + 1) % n])))
    pages.append(("404.html", build_404()))
    for name, html in pages:
        with open(os.path.join(HERE, name), "w") as f:
            f.write(html)
    today = datetime.date.today().isoformat()
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for name, _ in pages:
        if name == "404.html":
            continue
        loc = url() if name == "index.html" else url(name)
        prio = "1.0" if name == "index.html" else "0.8"
        sitemap.append(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod>"
                       f"<changefreq>monthly</changefreq><priority>{prio}</priority></url>")
    sitemap.append("</urlset>")
    open(os.path.join(HERE, "sitemap.xml"), "w").write("\n".join(sitemap) + "\n")
    open(os.path.join(HERE, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\nSitemap: " + url("sitemap.xml") + "\n")
    open(os.path.join(HERE, ".nojekyll"), "w").write("")
    print(f"wrote {len(pages)} pages")

    # --- cache-busting: stamp a content hash onto every asset reference ---
    import hashlib, glob, re
    def _ver(p):
        return hashlib.sha256(open(p, "rb").read()).hexdigest()[:8]
    assets = {p: _ver(p) for p in ("v2.css", "space.js", "v2.js") if os.path.exists(p)}
    for f in sorted(glob.glob("*.html")):
        src = open(f, encoding="utf-8").read()
        out = src
        for a, h in assets.items():
            out = re.sub(r'(href|src)="%s"' % re.escape(a), r'\1="%s?v=%s"' % (a, h), out)
        if out != src:
            open(f, "w", encoding="utf-8").write(out)
    print("asset versions", assets)


if __name__ == "__main__":
    main()
