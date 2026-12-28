#!/usr/bin/env python3
"""Builds the whole static portfolio. Run: python3 build_v2.py

Content (all 13 case projects, 3 external live demos, certifications, stack, timeline, contact)
lives in build.py so every fact keeps one source of truth. This script writes index.html,
all 13 case pages, 404.html, sitemap.xml, robots.txt and .nojekyll into this folder,
then stamps content-hash cache busters onto v2.css, space.js and v2.js."""
import os, json, html, datetime, importlib.util, hashlib, glob, re

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("v1build", os.path.join(HERE, "build.py"))
v1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v1)

PROJECTS = v1.PROJECTS
DEMOS = getattr(v1, "DEMOS", [])
CERT_ROWS = v1.CERT_ROWS
STACK = v1.STACK
TIMELINE = v1.TIMELINE

ORIGIN = "https://engadhamtamer.github.io/adham-portfolio"
CV_HREF = "links/Adham_Tamer_CV_December2026.pdf"
CV_FILENAME = "Adham Tamer - CV (December 2026).pdf"


def url(path=""):
    return ORIGIN + "/" + path.lstrip("/") if path else ORIGIN + "/"


EMAIL = v1.EMAIL
PHONE_DISPLAY = v1.PHONE_DISPLAY
PHONE_HREF = v1.PHONE_HREF
GH = v1.GH
LI = v1.LI
APEX = v1.APEX
TITLE = v1.TITLE

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='6' fill='%230A0908'/%3E"
           "%3Ccircle cx='16' cy='16' r='5.5' fill='%23FF5A1F'/%3E%3C/svg%3E")

NAV = [
    ("Work", "index.html#work"),
    ("Recognition", "index.html#award"),
    ("Apex", "index.html#apex"),
    ("About", "index.html#about"),
    ("Contact", "index.html#contact"),
]

# Category & visual metadata mapped cleanly by slug or demo number
CATEGORIES = {
    "fire-edge": ("edge-vision", "Edge & Vision"),
    "hieroglyph-detection": ("edge-vision", "Edge & Vision"),
    "smart-home-energy": ("edge-vision", "Edge & Vision"),
    "miqyas": ("edge-vision", "Edge & Vision"),
    "ai-doctor-friend": ("ai-graphs", "AI, NLP & Graphs"),
    "falkormg": ("ai-graphs", "AI, NLP & Graphs"),
    "wordnet-falkordb": ("ai-graphs", "AI, NLP & Graphs"),
    "movie-knowledge-graph": ("ai-graphs", "AI, NLP & Graphs"),
    "cinematch": ("ai-graphs", "AI, NLP & Graphs"),
    "sms-spam-detection": ("ai-graphs", "AI, NLP & Graphs"),
    "abdeen-barber-shop": ("live-erp", "Business & Live"),
    "elesnawy-automotive": ("live-erp", "Business & Live"),
    "midad-fitout-routing": ("live-erp", "Business & Live"),
    "roadvision": ("edge-vision", "Edge & Vision"),
}

VISUALS = {
    "ai-doctor-friend": {
        "hero": "assets/ai-doctor-friend-1280.webp",
        "fallback": "assets/ai-doctor-friend-1280.jpg",
        "thumb": "assets/ai-doctor-friend-720.webp",
        "alt": "Sculptural dark-studio acoustic waveform representing AI Doctor Friend clinical co-pilot",
        "caption": "Clinical Acoustic Intelligence · Shadow-Mode Safety",
    },
    "fire-edge": {
        "hero": "assets/fire-edge-1280.webp",
        "fallback": "assets/fire-edge-1280.jpg",
        "thumb": "assets/fire-edge-720.webp",
        "alt": "Precision anodized optical thermal and LiDAR visor hardware with subtle thermal contours",
        "caption": "Jetson Xavier NX · Thermal + LiDAR + IMU Fusion",
    },
    "hieroglyph-detection": {
        "hero": "assets/hieroglyph-detection-1280.webp",
        "fallback": "assets/hieroglyph-detection-1280.jpg",
        "thumb": "assets/hieroglyph-detection-720.webp",
        "alt": "Weathered Egyptian temple limestone reliefs with precision instance segmentation contours",
        "caption": "YOLOv8n-seg · 235,436 Annotated Epigraphic Masks",
    },
    "roadvision": {
        "hero": "assets/roadvision-1280.webp",
        "fallback": "assets/roadvision-1280.jpg",
        "thumb": "assets/roadvision-720.webp",
        "alt": "Fixed-camera motorway frame with YOLOv8 bounding boxes, persistent track ids, homography speed estimates, the counting line and the restricted zone",
        "caption": "YOLOv8n + ByteTrack \u00b7 Homography Speed & Four Alert Rules",
    },
    "miqyas": {
        "hero": "assets/miqyas-01-cv-replay.webp",
        "fallback": "assets/miqyas-01-cv-replay.jpg",
        "thumb": "assets/miqyas-720.webp",
        "alt": "Miqyas interactive CV pipeline replay workbench showing pre-inference privacy masks, homography grid, and derived telemetry",
        "caption": "Derived-Only CV Pipeline · 0 Raw Frames Retained",
    },
}

# Deep technical notes for the AI Doctor Friend interactive 5-step pipeline explorer
CLINICAL_NOTES = [
    ("01 · Acoustic Capture & Diarization",
     "Streams mixed Egyptian Arabic and English medical speech via Chrome Web Speech API (ar-EG) and faster-whisper-medium with speaker diarization so doctor and patient utterances stay cleanly separated."),
    ("02 · Dual-Backend Clinical Reasoning",
     "Runs Gemma 4 31B on hosted inference or gemma4:e4b locally through Ollama — keeping clinical summarization and differential reasoning fast and adaptable to clinic connectivity."),
    ("03 · Live Structured Documentation",
     "Generates structured SOAP notes as the consultation unfolds, proposes non-repeating clinical follow-up questions, and surfaces calibrated differential diagnosis probabilities without interrupting the room."),
    ("04 · Shadow-Mode Prescription Safety",
     "Screens prescriptions through both a deterministic drug-interaction rule engine and an LLM reasoning engine in shadow mode, guarded by an anti-hallucination validator that drops any alert citing a drug absent from the record."),
    ("05 · Certified Clinic Handover",
     "Populates the clinic's own .docx, .pdf, or .html template into a certified A4 printout and commits longitudinal labs, imaging, and e-prescriptions straight into the EHR."),
]

# Stack-to-proof mapping linking every skill area to real shipped systems
STACK_PROOF = {
    "Languages": ["fire-edge", "miqyas", "falkormg", "midad-fitout-routing", "cinematch"],
    "ML and deep learning": ["fire-edge", "hieroglyph-detection", "miqyas", "smart-home-energy", "sms-spam-detection", "cinematch"],
    "Computer vision": ["fire-edge", "hieroglyph-detection", "miqyas"],
    "NLP and generative AI": ["ai-doctor-friend", "falkormg", "movie-knowledge-graph", "wordnet-falkordb", "sms-spam-detection"],
    "Cloud and DevOps": ["ai-doctor-friend", "miqyas", "falkormg", "wordnet-falkordb", "cinematch"],
    "Edge and robotics": ["fire-edge", "smart-home-energy", "miqyas"],
    "Web": ["ai-doctor-friend", "abdeen-barber-shop", "elesnawy-automotive", "cinematch", "falkormg"],
    "Business systems": ["miqyas", "elesnawy-automotive", "midad-fitout-routing", "abdeen-barber-shop", "demo-15", "demo-16", "demo-17", "demo-18"],
}


def format_title(title):
    """Wrap Arabic segments in <bdi lang='ar' dir='rtl'> for crisp bidirectional typography."""
    if " · " in title:
        left, right = title.split(" · ", 1)
        if any("\u0600" <= ch <= "\u06FF" for ch in right):
            return f'{html.escape(left)} · <bdi lang="ar" dir="rtl">{html.escape(right)}</bdi>'
    return html.escape(title)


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
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#0A0908">
<meta name="author" content="Adham Tamer">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Adham Tamer">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{url(og_image)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{url(og_image)}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="v2.css">{ld_block}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="scroll-rail" aria-hidden="true"><i></i></div>
<canvas id="space" aria-hidden="true"></canvas>
<div class="veil" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>
<div class="cursor" aria-hidden="true"><i class="ring"></i><i class="dot"></i><em class="label"></em></div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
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
    repo = next((u for t, u in p["links"] if "GitHub" in t), None)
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
  <a class="brand" href="index.html" aria-label="Adham Tamer, home">
    <span class="brand-monogram" aria-hidden="true">AT</span>
    <span class="brand-name">Adham Tamer</span>
  </a>
  <nav aria-label="Primary">{links}</nav>
  <div class="top-end">
    <button class="cmd" type="button" aria-label="Open command palette" data-palette-open><span>Jump</span><kbd>⌘K</kbd></button>
    <a class="cv-pill" href="{CV_HREF}" download="{CV_FILENAME}" data-magnet>CV ↓</a>
    <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu" data-menu-open><span class="mb-ico" aria-hidden="true"><i></i><i></i><i></i></span></button>
  </div>
</header>"""


def palette():
    total_systems = len(PROJECTS) + len(DEMOS)
    proj_items = "".join(
        f'<li data-search="{html.escape(p["stack"] + " " + p["short"])}">'
        f'<a href="{p["slug"]}.html"><span class="n">{p["n"]}</span>'
        f'<span class="t">{format_title(p["title"])}</span>'
        f'<span class="m">{html.escape(p["metric"])} · {html.escape(p["metric_label"])}</span></a></li>'
        for p in PROJECTS
    )
    demo_items = "".join(
        f'<li data-search="{html.escape(d.get("stack", "") + " " + d["short"])}">'
        f'<a href="{d["href"]}" target="_blank" rel="noopener"><span class="n">{d["n"]}</span>'
        f'<span class="t">{format_title(d["title"])} ↗</span>'
        f'<span class="m">{html.escape(d["metric"])} · {html.escape(d["metric_label"])}</span></a></li>'
        for d in DEMOS
    )
    secs = "".join(
        f'<li><a href="index.html#{sid}"><span class="n">§</span>'
        f'<span class="t">{name}</span><span class="m">section</span></a></li>'
        for sid, name in [
            ("work", f"Selected work ({total_systems} systems)"),
            ("award", "CU-AI NEXUS 2026 Recognition"),
            ("apex", "Apex Group"),
            ("about", "About, timeline & stack"),
            ("contact", "Contact"),
        ]
    )
    return f"""<dialog class="palette" id="palette" aria-label="Command palette">
  <form method="dialog" class="palette-head">
    <input type="search" id="palette-input" placeholder="Search {total_systems} systems, stacks (PyTorch, FalkorDB, Jetson…), or actions…" autocomplete="off" spellcheck="false">
    <kbd>esc</kbd>
  </form>
  <ul class="palette-list" id="palette-list">
    <li data-search="resume pdf download cv"><a href="{CV_HREF}" download="{CV_FILENAME}"><span class="n">↓</span><span class="t">Download CV (PDF)</span><span class="m">Dec 2026</span></a></li>
    <li data-search="copy email contact mail"><button type="button" data-copy="{EMAIL}" data-copy-msg="Email copied: {EMAIL}"><span class="n">⎘</span><span class="t">Copy email address</span><span class="m">{EMAIL}</span></button></li>
    <li data-search="miqyas live workbench demo cv queue erlang rtl"><a href="miqyas-demo/index.html"><span class="n">▶</span><span class="t">Launch Miqyas · <bdi lang="ar" dir="rtl">مِقياس</bdi> Live Workbench</span><span class="m">Interactive Demo</span></a></li>
    <li data-search="links card qr nfc whatsapp"><a href="links/index.html"><span class="n">↗</span><span class="t">Digital Contact Card (/links)</span><span class="m">WhatsApp · CV · Socials</span></a></li>
    {proj_items}{demo_items}{secs}
    <li><a href="{LI}" target="_blank" rel="noopener"><span class="n">↗</span><span class="t">LinkedIn</span><span class="m">in/adhamtamer</span></a></li>
    <li><a href="{GH}" target="_blank" rel="noopener"><span class="n">↗</span><span class="t">GitHub</span><span class="m">EngAdhamTamer</span></a></li>
    <li><a href="{APEX}" target="_blank" rel="noopener"><span class="n">↗</span><span class="t">Apex Group</span><span class="m">apexerp.dev</span></a></li>
  </ul>
  <p class="palette-foot"><span>↑↓ navigate · ↵ open · esc close</span><span>{total_systems} systems indexed</span></p>
</dialog>"""


def menu():
    items = "".join(
        f'<a href="{h}"><span class="mt">{t}</span><span class="mn mono">{i:02d}</span></a>'
        for i, (t, h) in enumerate(NAV, 1)
    )
    cases = "".join(
        f'<li><a href="{p["slug"]}.html"><span class="cn mono">{p["n"]}</span>{format_title(p["title"])}</a></li>'
        for p in PROJECTS
    )
    return f"""<dialog class="menu" id="menu" aria-label="Site navigation">
  <div class="menu-in">
    <div class="menu-top">
      <span class="mono">Index · Adham Tamer</span>
      <button class="menu-btn menu-btn-sheet" type="button" data-menu-close aria-label="Close menu" aria-expanded="true"><span class="mb-ico" aria-hidden="true"><i></i><i></i><i></i></span></button>
    </div>
    <nav class="menu-nav">{items}</nav>
    <div class="menu-cases">
      <p class="mono menu-lab">Case files ({len(PROJECTS)})</p>
      <ul>{cases}</ul>
    </div>
    <div class="menu-foot mono">
      <a href="{CV_HREF}" download="{CV_FILENAME}">Download CV ↓</a>
      <a href="links/index.html">Contact Card ↗</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a>
    </div>
  </div>
</dialog>"""


def foot():
    return f"""<footer class="foot" id="foot">
  <div class="foot-inner">
    <div class="foot-top">
      <p class="foot-big">Let's build something that has to work outside a notebook.</p>
      <a class="btn-ghost" href="#top" data-magnet>Back to top ↑</a>
    </div>
    <div class="foot-links">
      <a href="mailto:{EMAIL}" data-magnet>{EMAIL}</a>
      <a href="tel:{PHONE_HREF}" data-magnet>{PHONE_DISPLAY}</a>
      <a href="{GH}" target="_blank" rel="noopener" data-magnet>GitHub</a>
      <a href="{LI}" target="_blank" rel="noopener" data-magnet>LinkedIn</a>
      <a href="{APEX}" target="_blank" rel="noopener" data-magnet>Apex Group</a>
      <a href="links/index.html" data-magnet>Links Card</a>
      <a href="{CV_HREF}" download="{CV_FILENAME}" data-magnet>CV (PDF)</a>
    </div>
    <div class="foot-bottom mono">
      <p class="foot-fine">© 2026 Adham Tamer · Ismailia, Egypt</p>
      <p class="foot-fine"><span data-clock>--:-- EET</span> · Press ⌘K to jump anywhere</p>
    </div>
  </div>
</footer>
<script src="space.js" defer></script>
<script src="v2.js" defer></script>
</body>
</html>"""


def render_flagships():
    doc = next(x for x in PROJECTS if x["slug"] == "ai-doctor-friend")
    fire = next(x for x in PROJECTS if x["slug"] == "fire-edge")
    hiero = next(x for x in PROJECTS if x["slug"] == "hieroglyph-detection")

    doc_vis = VISUALS["ai-doctor-friend"]
    fire_vis = VISUALS["fire-edge"]
    hiero_vis = VISUALS["hieroglyph-detection"]

    pipe_btns = []
    for idx, (n, t, d) in enumerate(doc["pipe"]):
        note_k, note_v = CLINICAL_NOTES[idx]
        active = " active" if idx == 0 else ""
        pressed = "true" if idx == 0 else "false"
        pipe_btns.append(
            f'<li><button type="button" class="pipe-step{active}" data-pipe-step '
            f'aria-pressed="{pressed}" data-pipe-title="{html.escape(note_k)}" '
            f'data-pipe-note="{html.escape(note_v)}">'
            f'<span class="sn mono">{n}</span><span class="st">{html.escape(t)}</span>'
            f'<span class="sbar" aria-hidden="true"></span>'
            f'<span class="sd">{html.escape(d)}</span></button></li>'
        )
    init_k, init_v = CLINICAL_NOTES[0]

    return f"""
    <article class="flagship-hero" id="flagship-clinical">
      <div class="flagship-left">
        <p class="flag-kicker mono"><span>Flagship · 01 / National Winner</span><span>2026 · Yashfii Production</span></p>
        <div class="flagship-visual">
          <picture>
            <source type="image/webp" srcset="{doc_vis['hero']}">
            <img src="{doc_vis['fallback']}" width="1280" height="720" alt="{doc_vis['alt']}" decoding="async">
          </picture>
          <span class="visual-tag mono">{doc_vis['caption']}</span>
        </div>
        <h3 class="flag-title"><a href="{doc['slug']}.html" data-cursor="open">{doc['title']}</a></h3>
        <p class="flag-lede">{doc['tagline']}</p>
        <dl class="flag-metrics">
          <div><dt>1st place</dt><dd>CU-AI NEXUS 2026, Cairo Univ.</dd></div>
          <div><dt>EGP 100K</dt><dd>National team prize</dd></div>
          <div><dt>5 portals</dt><dd>Live at doctor.yashfii.com</dd></div>
        </dl>
        <div class="flag-actions">
          <a class="btn-primary" href="{doc['slug']}.html" data-magnet data-cursor="open">Read case study →</a>
          <a class="btn-ghost" href="https://doctor.yashfii.com" target="_blank" rel="noopener" data-magnet data-cursor="demo">Live product ↗</a>
        </div>
      </div>
      <div class="flagship-right">
        <div class="pipe-explorer-head mono">
          <span>Interactive clinical pipeline</span>
          <span>Hover or click a stage</span>
        </div>
        <ol class="pipe-steps">{"".join(pipe_btns)}</ol>
        <div class="pipe-inspector" aria-live="polite">
          <p class="pipe-inspector-k mono" id="pipe-inspector-k">{html.escape(init_k)}</p>
          <p class="pipe-inspector-v" id="pipe-inspector-v">{html.escape(init_v)}</p>
        </div>
      </div>
    </article>

    <div class="flagship-pair">
      <article class="flagship-card" id="flagship-fire-edge">
        <p class="flag-kicker mono"><span>Flagship · 02 / Edge AI &amp; AR</span><span>Jetson Xavier NX · ROS</span></p>
        <div class="flagship-visual">
          <picture>
            <source type="image/webp" srcset="{fire_vis['hero']}">
            <img src="{fire_vis['fallback']}" width="1280" height="720" alt="{fire_vis['alt']}" decoding="async">
          </picture>
          <span class="visual-tag mono">{fire_vis['caption']}</span>
        </div>
        <h3><a href="{fire['slug']}.html" data-cursor="open">{fire['title']}</a></h3>
        <p class="fc-desc">{fire['tagline']}</p>
        <div class="sensor-tabs" role="tablist" aria-label="FIRE-EDGE sensor fusion specifications">
          <button type="button" class="sensor-tab active" role="tab" aria-selected="true" data-sensor-tab data-spec="FLIR Lepton 3.5 · YOLOv8n TensorRT FP16" data-val="35 ms · 85% mAP">Thermal</button>
          <button type="button" class="sensor-tab" role="tab" aria-selected="false" data-sensor-tab data-spec="5-DoF Kalman Fusion · IMU 100Hz + LiDAR 10Hz" data-val="0.3 m/min drift">Sensor Fusion</button>
          <button type="button" class="sensor-tab" role="tab" aria-selected="false" data-sensor-tab data-spec="Full field kit vs $10,000+ commercial AR" data-val="$2,470 · 12 W">Hardware</button>
          <button type="button" class="sensor-tab" role="tab" aria-selected="false" data-sensor-tab data-spec="Kopin OLED micro-display + OpenCV HUD" data-val="10,000 nits">Optics</button>
        </div>
        <div class="sensor-readout" aria-live="polite">
          <span id="sensor-spec">FLIR Lepton 3.5 · YOLOv8n TensorRT FP16</span>
          <strong id="sensor-val">35 ms · 85% mAP</strong>
        </div>
        <div class="fc-foot">
          <div class="fc-metric"><b>{fire['metric']}</b><span>{fire['metric_label']}</span></div>
          <a class="fc-go mono" href="{fire['slug']}.html" data-cursor="open">Open case →</a>
        </div>
      </article>

      <article class="flagship-card" id="flagship-hieroglyph">
        <p class="flag-kicker mono"><span>Flagship · 03 / Computer Vision</span><span>Instance Segmentation</span></p>
        <div class="flagship-visual">
          <picture>
            <source type="image/webp" srcset="{hiero_vis['hero']}">
            <img src="{hiero_vis['fallback']}" width="1280" height="720" alt="{hiero_vis['alt']}" decoding="async">
          </picture>
          <span class="visual-tag mono">{hiero_vis['caption']}</span>
        </div>
        <h3><a href="{hiero['slug']}.html" data-cursor="open">{hiero['title']}</a></h3>
        <p class="fc-desc">{hiero['tagline']}</p>
        <div class="sensor-readout">
          <span>CLAHE + Non-Local Means Denoising → YOLOv8n-seg</span>
          <strong>235,436 masks</strong>
        </div>
        <div class="fc-foot">
          <div class="fc-metric"><b>{hiero['metric']}</b><span>{hiero['metric_label']}</span></div>
          <a class="fc-go mono" href="{hiero['slug']}.html" data-cursor="open">Open case →</a>
        </div>
      </article>
    </div>"""


def catalog_row_project(p):
    cat_key, cat_lbl = CATEGORIES.get(p["slug"], ("ai-graphs", "AI & Engineering"))
    vis = VISUALS.get(p["slug"])
    img_attr = f' data-img="{vis["thumb"]}"' if vis else ""
    return f"""<li class="proj" data-proj data-cat="{cat_key}" data-cat-label="{cat_lbl}" data-year="{html.escape(p['year'])}" data-stack="{html.escape(p['stack'])}"{img_attr}>
  <a href="{p['slug']}.html" data-cursor="open">
    <span class="proj-n mono">{p['n']}</span>
    <span class="proj-body">
      <span class="proj-top-line">
        <span class="proj-title">{format_title(p['title'])}</span>
        <span class="proj-cat mono">{cat_lbl}</span>
      </span>
      <span class="proj-short">{html.escape(p['short'])}</span>
    </span>
    <span class="proj-metric"><b>{html.escape(p['metric'])}</b><span>{html.escape(p['metric_label'])}</span></span>
    <span class="proj-go" aria-hidden="true">→</span>
  </a>
</li>"""


def catalog_row_demo(d):
    cat_key, cat_lbl = "live-erp", "Business & Live"
    stack = d.get("stack", "Live public interactive demo")
    return f"""<li class="proj" data-proj data-cat="{cat_key}" data-cat-label="{cat_lbl}" data-year="2026" data-stack="{html.escape(stack)}">
  <a href="{d['href']}" target="_blank" rel="noopener" data-cursor="demo">
    <span class="proj-n mono">{d['n']}</span>
    <span class="proj-body">
      <span class="proj-top-line">
        <span class="proj-title">{format_title(d['title'])}</span>
        <span class="proj-cat mono">Live Demo ↗</span>
      </span>
      <span class="proj-short">{html.escape(d['short'])}</span>
    </span>
    <span class="proj-metric"><b>{html.escape(d['metric'])}</b><span>{html.escape(d['metric_label'])}</span></span>
    <span class="proj-go" aria-hidden="true">↗</span>
  </a>
</li>"""


def render_stack_explorer():
    proj_by_slug = {p["slug"]: {"title": p["title"], "href": p["slug"] + ".html", "ext": False} for p in PROJECTS}
    for d in DEMOS:
        proj_by_slug[f"demo-{d['n']}"] = {"title": d["title"], "href": d["href"], "ext": True}

    buttons = []
    first_name = ""
    first_links_html = ""
    for idx, (k, v) in enumerate(STACK):
        keys = STACK_PROOF.get(k, [])
        items = [proj_by_slug[x] for x in keys if x in proj_by_slug]
        data_json = html.escape(json.dumps(items, ensure_ascii=False))
        active = " active" if idx == 0 else ""
        pressed = "true" if idx == 0 else "false"
        buttons.append(
            f'<button type="button" class="stack-item{active}" data-stack-key '
            f'aria-pressed="{pressed}" data-stack-name="{html.escape(k)}" '
            f'data-stack-projects="{data_json}">'
            f'<span class="sk mono">{html.escape(k)}</span>'
            f'<span class="sv">{html.escape(v)}</span></button>'
        )
        if idx == 0:
            first_name = f"Built with {k} ({len(items)})"
            first_links_html = "".join(
                f'<a href="{it["href"]}"' + (' target="_blank" rel="noopener"' if it["ext"] else '') +
                f'>{format_title(it["title"])}{" ↗" if it["ext"] else " →"}</a>'
                for it in items
            )

    return f"""
      <div>
        <div class="mini-head">
          <h3 class="mini mono">Engineering Stack</h3>
          <span class="mini-hint mono">Click any row to inspect proof</span>
        </div>
        <div class="stack-list">{"".join(buttons)}</div>
        <div class="stack-proof" aria-live="polite">
          <p class="stack-proof-label mono" id="stack-proof-label">{html.escape(first_name)}</p>
          <div class="stack-proof-links" id="stack-proof-links">{first_links_html}</div>
        </div>
      </div>"""


def build_home():
    total_systems = len(PROJECTS) + len(DEMOS)
    c_edge = sum(1 for p in PROJECTS if CATEGORIES.get(p["slug"], ("", ""))[0] == "edge-vision")
    c_ai = sum(1 for p in PROJECTS if CATEGORIES.get(p["slug"], ("", ""))[0] == "ai-graphs")
    c_erp = sum(1 for p in PROJECTS if CATEGORIES.get(p["slug"], ("", ""))[0] == "live-erp") + len(DEMOS)

    all_rows = "".join(catalog_row_project(p) for p in PROJECTS) + "".join(catalog_row_demo(d) for d in DEMOS)
    certs = "".join(
        f'<li class="certs-grp mono">{html.escape(g)}</li>' + "".join(
            f'<li><span class="c">{html.escape(n)}</span>'
            + (f'<span class="h">{html.escape(h)}</span>' if h else '')
            + f'<span class="d mono">{html.escape(d)}</span></li>'
            for n, h, d in rows)
        for g, rows in CERT_ROWS
    )
    timeline = "".join(
        f'<li><span class="t mono">{html.escape(w)}</span><span class="r">{html.escape(r)}</span><span class="p">{html.escape(pl)}</span></li>'
        for w, r, pl in TIMELINE
    )
    sectors = "".join(
        f'<li class="mono">{s}</li>'
        for s in ["Construction", "Transport", "Trading", "Warehousing", "Accounting", "Manufacturing", "Retail", "Healthcare"]
    )

    return head(
        "Adham Tamer · AI Engineer & Systems Builder",
        "Adham Tamer is an AI engineer building systems that run outside a notebook: edge AI, computer vision, knowledge graphs, and production ERP. 1st Place CU-AI NEXUS 2026. Co-founder and CTO of Apex Group.",
        url(),
        og_image="og-home.jpg",
        ld=ld_home(),
    ) + topnav() + palette() + menu() + f"""
<main id="main">
  <section class="hero" id="hero">
    <div class="hero-meta mono">
      <div class="hero-meta-group">
        <span>Ismailia, Egypt</span>
        <span class="sep" aria-hidden="true">/</span>
        <span data-clock>--:-- EET</span>
      </div>
      <div class="hero-meta-group">
        <span class="accent-txt">1st Place · CU-AI NEXUS 2026</span>
        <span class="sep" aria-hidden="true">/</span>
        <span>Open to AI &amp; ML Roles</span>
      </div>
    </div>

    <h1 class="display" data-split>Adham<br>Tamer</h1>
    <p class="hero-sub">{html.escape(TITLE)}</p>

    <div class="hero-row">
      <div class="hero-main">
        <p class="lede">
          <span class="l-turn">Most models die in the notebook.</span>
          <span class="l-proof"><em>Mine have to work:</em> a fire in a burning building, a script nobody has catalogued, a company that opens on Monday.</span>
        </p>

        <div class="hero-actions">
          <a class="btn-primary" href="#work" data-magnet>Explore {total_systems} systems ↓</a>
          <a class="btn-ghost" href="{CV_HREF}" download="{CV_FILENAME}" data-magnet>Download CV ↓</a>
          <button class="btn-ghost" type="button" data-copy="{EMAIL}" data-copy-msg="Email copied: {EMAIL}" data-cursor="copy" data-magnet>Copy email</button>
        </div>

        <dl class="facts mono">
          <div><dt>Current Role</dt><dd>Co-founder &amp; CTO, Apex Group · AI Intern, Yashfii</dd></div>
          <div><dt>Education</dt><dd>B.Eng. Artificial Intelligence · NINU (2022–2027)</dd></div>
        </dl>
      </div>

      <figure class="portrait-stage">
        <div class="portrait-frame">
          <picture>
            <source type="image/webp" srcset="adham-480.webp 480w, adham-900.webp 900w" sizes="(max-width:960px) 300px, 340px">
            <img src="adham-900.jpg" srcset="adham-480.jpg 480w, adham-900.jpg 900w" sizes="(max-width:960px) 300px, 340px" width="900" height="879" alt="Adham Tamer, AI Engineer" fetchpriority="high" decoding="async">
          </picture>
        </div>
        <figcaption class="portrait-cap mono"><span>FIG. 01 · ADHAM TAMER</span><span>30.59°N 32.27°E</span></figcaption>
      </figure>
    </div>
  </section>

  <section class="proof-band" aria-label="Key engineering metrics">
    <div class="proof-grid">
      <div class="proof-item hl"><span class="proof-val">1st</span><span class="proof-lbl">CU-AI NEXUS 2026 · 217 teams, 36 universities</span></div>
      <div class="proof-item"><span class="proof-val">35 ms</span><span class="proof-lbl">Edge YOLOv8n TensorRT on Jetson Xavier NX</span></div>
      <div class="proof-item"><span class="proof-val">3.8M</span><span class="proof-lbl">RDF triples &amp; 1.6M ontology nodes in FalkorDB</span></div>
      <div class="proof-item"><span class="proof-val">{total_systems}</span><span class="proof-lbl">Shipped AI, vision, graph &amp; ERP systems</span></div>
      <div class="proof-item"><span class="proof-val">EGP 100K</span><span class="proof-lbl">National hackathon prize · Live at Yashfii</span></div>
    </div>
  </section>

  <section class="station" id="work">
    <div class="station-head">
      <span class="num mono">01</span>
      <h2>Selected work</h2>
      <p class="station-note">{total_systems} systems across edge AI, clinical GenAI, knowledge graphs, and production business software. Each one built for a constraint that made it real.</p>
    </div>

    {render_flagships()}

    <div class="catalog-bar">
      <p class="catalog-title mono"><strong>Complete Index</strong> · <span id="catalog-count">{total_systems} systems</span></p>
      <div class="filters" role="group" aria-label="Filter projects by domain">
        <button type="button" class="filter-btn active" data-filter="all" aria-pressed="true">All <em>{total_systems}</em></button>
        <button type="button" class="filter-btn" data-filter="edge-vision" aria-pressed="false">Edge &amp; Vision <em>{c_edge}</em></button>
        <button type="button" class="filter-btn" data-filter="ai-graphs" aria-pressed="false">AI, NLP &amp; Graphs <em>{c_ai}</em></button>
        <button type="button" class="filter-btn" data-filter="live-erp" aria-pressed="false">Business &amp; Live <em>{c_erp}</em></button>
      </div>
    </div>

    <ul class="projects">{all_rows}</ul>
  </section>

  <div class="hover-preview" id="hover-preview" aria-hidden="true">
    <div class="hp-media"><img src="" alt=""></div>
    <div class="hp-body">
      <div class="hp-head mono"><span class="hp-cat"></span><span class="hp-year"></span></div>
      <p class="hp-stack"></p>
    </div>
  </div>

  <section class="station" id="award">
    <div class="award-shell">
      <div class="award-top mono">
        <p class="num">02 · National Recognition</p>
        <span class="tag">Cairo University · Television Coverage</span>
      </div>
      <p class="award-line">First place, <b>CU-AI NEXUS 2026</b>, Cairo University.</p>
      <div class="award-cols">
        <div class="award-copy">
          <p>EGP 100,000 team prize with Dengineers — seven students across different universities who built <b>AI Doctor Friend</b>, the Egyptian-dialect clinical co-pilot now shipping live at Yashfii under <b>AIFriendDoc</b>.</p>
          <p>Egyptian television covered the win on Channel 4 (<bdi lang="ar" dir="rtl">القنال اليوم</bdi>), and Prof. Adel Hassan (President of New Ismailia National University) together with Prof. Osama Nassar (Dean of Engineering) formally honoured the team.</p>
          <div class="hero-actions">
            <a class="btn-primary" href="ai-doctor-friend.html" data-magnet>Explore the architecture →</a>
            <a class="btn-ghost" href="https://doctor.yashfii.com" target="_blank" rel="noopener" data-magnet>doctor.yashfii.com ↗</a>
          </div>
        </div>
        <div class="award-stats">
          <div><b>1,033</b><span>Students competing</span></div>
          <div><b>217</b><span>Engineering teams</span></div>
          <div><b>36</b><span>Universities represented</span></div>
          <div><b>40</b><span>Expert judges</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="station apex" id="apex">
    <div class="station-head">
      <span class="num mono">03</span>
      <h2>Apex Group</h2>
      <p class="station-note">The other half of the work: a company that ships business systems. I co-founded Apex Group in June 2026 and lead the technical side — from ERP architecture to production cloud infrastructure.</p>
    </div>
    <div class="apex-grid">
      <article class="apex-card"><span class="mono">01</span><h3>Business systems</h3><p>ERP implementation, customisation, migration and support, mostly Odoo, mapped to how the company actually works.</p></article>
      <article class="apex-card"><span class="mono">02</span><h3>Business advisory</h3><p>Financial and management consulting, operational review, audit support and feasibility studies.</p></article>
      <article class="apex-card"><span class="mono">03</span><h3>Web and digital</h3><p>Company sites, e-commerce, landing pages and search, built to be maintained rather than relaunched.</p></article>
      <article class="apex-card"><span class="mono">04</span><h3>Cloud and infrastructure</h3><p>Hosting, server setup, migrations and the boring availability work that nobody notices until it fails.</p></article>
    </div>
    <div class="apex-foot">
      <ul class="apex-sectors" aria-label="Industries served">{sectors}</ul>
      <a class="apex-link" href="{APEX}" target="_blank" rel="noopener" data-magnet><span>apexerp.dev</span><i>↗</i></a>
    </div>
  </section>

  <section class="station about" id="about">
    <div class="station-head">
      <span class="num mono">04</span>
      <h2>How I got here</h2>
      <p class="station-note">The model is the easy part. Everything after the notebook is where engineering begins.</p>
    </div>

    <div class="about-story">
      <div class="about-manifesto">
        <p class="lead-q">I am an AI engineering student in Ismailia who kept getting asked to fix the thing after the model worked.</p>
        <p>Most of what I build starts from a hard constraint rather than a paper. FIRE-EDGE had to answer in 35 ms on a Jetson board with zero cloud and zero GPS. The energy agent had to run on a Raspberry Pi. The barber shop had to take bookings on a phone over a slow connection.</p>
        <p>At Apex Group the same constraint looks like a warehouse counting stock by hand, or a clinic running on fast Egyptian Arabic while the next patient waits outside. I enjoy both ends of it: the algorithm, and the Tuesday morning when real people depend on it.</p>
      </div>
      <ol class="timeline">{timeline}</ol>
    </div>

    <div class="two-col">
      {render_stack_explorer()}
      <div>
        <div class="mini-head">
          <h3 class="mini mono">Training &amp; Certifications</h3>
          <span class="mini-hint mono">NVIDIA · AWS · NTI · ITI</span>
        </div>
        <ul class="certs">{certs}</ul>
      </div>
    </div>
  </section>

  <section class="station contact" id="contact">
    <div class="contact-shell">
      <p class="num mono">05 · Contact</p>
      <h2 class="contact-big">The work is the argument.<br>The rest is a conversation.</h2>
      <div class="contact-channels">
        <a class="contact-li" href="{LI}" target="_blank" rel="noopener" data-magnet data-cursor="open">LinkedIn · in/adhamtamer<span class="ca" aria-hidden="true">↗</span></a>
        <a class="contact-mail" href="mailto:{EMAIL}" data-magnet data-cursor="mail">{EMAIL}</a>
      </div>
      <div class="contact-utility">
        <button class="btn-primary" type="button" data-copy="{EMAIL}" data-copy-msg="Email copied: {EMAIL}" data-cursor="copy" data-magnet>Copy email</button>
        <a class="btn-ghost" href="{CV_HREF}" download="{CV_FILENAME}" data-magnet>Download CV (PDF) ↓</a>
        <a class="btn-ghost" href="https://wa.me/201098277469" target="_blank" rel="noopener" data-magnet>WhatsApp ↗</a>
        <a class="btn-ghost" href="links/index.html" data-magnet>All links &amp; vCard →</a>
      </div>
      <p class="contact-fine mono">{PHONE_DISPLAY} · Ismailia, Egypt · <span data-clock>--:-- EET</span> · Replies in English or Arabic</p>
    </div>
  </section>
</main>
""" + foot()


def build_case(p, prev, nxt):
    total_cases = len(PROJECTS)
    toc_links = []
    secs = ""
    for num, title, body in p["sections"]:
        sec_id = f"sec-{num}"
        toc_links.append(f'<a href="#{sec_id}"><span class="mono">{num}</span>{html.escape(title)}</a>')
        if body == "PIPE":
            body = '<div class="pipe">' + "".join(
                f'<div><span class="n mono">{n}</span><div><b>{html.escape(t)}</b><span>{html.escape(d)}</span></div></div>'
                for n, t, d in p["pipe"]) + "</div>"
        secs += f"""
      <section class="case-body" id="{sec_id}">
        <div class="case-body-head"><span class="mono num">{num}</span><h3>{html.escape(title)}</h3></div>
        <div class="main">{body}</div>
      </section>"""

    metrics = '<div class="metrics">' + "".join(
        f"<div><b>{html.escape(v)}</b><span>{html.escape(l)}</span></div>" for v, l in p["metrics"]
    ) + "</div>" if p["metrics"] else ""

    meta_links = " · ".join(
        f'<a href="{u}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else '') + f'>{html.escape(t)} {"↗" if u.startswith("http") else "→"}</a>'
        for t, u in p["links"]
    ) or "Code private"

    cta_btns = []
    for idx, (lbl, href) in enumerate(p["links"]):
        cls = "btn-primary" if idx == 0 else "btn-ghost"
        ext = href.startswith("http")
        attrs = ' target="_blank" rel="noopener"' if ext else ''
        cta_btns.append(f'<a class="{cls}" href="{href}"{attrs} data-magnet>{html.escape(lbl)} {"↗" if ext else "→"}</a>')
    case_url = url(p["slug"] + ".html")
    cta_btns.append(f'<button class="btn-ghost" type="button" data-copy="{case_url}" data-copy-msg="Case link copied" data-cursor="copy" data-magnet>Copy case link</button>')

    vis = VISUALS.get(p["slug"])
    if vis:
        visual_block = f"""
      <div class="case-visual-hero">
        <picture>
          <source type="image/webp" srcset="{vis['hero']}">
          <img src="{vis['fallback']}" width="1280" height="720" alt="{vis['alt']}" fetchpriority="high" decoding="async">
        </picture>
      </div>"""
    elif p.get("pipe"):
        nodes = "".join(
            f'<div class="bp-node"><span class="n mono">STAGE {n}</span><b>{html.escape(t)}</b><span>{html.escape(d)}</span></div>'
            for n, t, d in p["pipe"]
        )
        visual_block = f"""
      <div class="case-visual-hero case-blueprint">
        <div class="bp-head mono"><span>System Architecture Flow</span><span>{len(p['pipe'])} stages</span></div>
        <div class="bp-nodes">{nodes}</div>
      </div>"""
    else:
        visual_block = ""

    og_file = f"og-{p['slug']}.jpg"
    if not os.path.exists(os.path.join(HERE, og_file)):
        og_file = "og-home.jpg"

    return head(
        f"{p['title']} · Adham Tamer",
        p["short"],
        url(p["slug"] + ".html"),
        "case",
        og_image=og_file,
        ld=ld_case(p),
    ) + topnav() + palette() + menu() + f"""
<main id="main">
  <article class="case">
    <header class="case-head">
      <div class="case-nav-top">
        <a class="back mono" href="index.html#work" data-magnet>← All {len(PROJECTS) + len(DEMOS)} systems</a>
        <span class="mono" style="color:var(--dim-2)">Case {p['n']} / {total_cases:02d}</span>
      </div>
      <p class="case-kicker mono">{CATEGORIES.get(p['slug'], ('', 'Engineering Case'))[1]} · {html.escape(p['year'])}</p>
      <h1 class="display case-title" data-split>{format_title(p['title'])}</h1>
      <p class="case-lede">{html.escape(p['tagline'])}</p>
      <div class="case-cta-row">{"".join(cta_btns)}</div>
      {visual_block}
      <div class="case-meta">
        <div><span class="k mono">Role</span><span class="v">{html.escape(p['role'])}</span></div>
        <div><span class="k mono">Year</span><span class="v">{html.escape(p['year'])}</span></div>
        <div><span class="k mono">Stack</span><span class="v">{html.escape(p['stack'])}</span></div>
        <div><span class="k mono">Links</span><span class="v">{meta_links}</span></div>
      </div>
      {metrics}
    </header>

    <div class="case-layout">
      <aside class="case-toc" aria-label="On this page">
        <p class="case-toc-lab mono">Contents</p>
        {"".join(toc_links)}
      </aside>
      <div class="case-sections">{secs}</div>
    </div>

    <nav class="pager" aria-label="Adjacent case studies">
      <a class="prev" href="{prev['slug']}.html" data-magnet><span class="k mono">← Previous · {prev['n']}</span><span class="t">{format_title(prev['title'])}</span></a>
      <a class="next" href="{nxt['slug']}.html" data-magnet><span class="k mono">Next · {nxt['n']} →</span><span class="t">{format_title(nxt['title'])}</span></a>
    </nav>
  </article>
</main>
""" + foot()


def build_404():
    return head("Not found · Adham Tamer", "That page does not exist.", url("404.html"), "case") + topnav() + palette() + menu() + f"""
<main id="main"><article class="case"><header class="case-head">
<p class="case-kicker mono">404 · Not Found</p>
<h1 class="display case-title">Off the map</h1>
<p class="case-lede">This page does not exist, or it moved.</p>
<div class="case-cta-row">
  <a class="btn-primary" href="index.html" data-magnet>Back to the portfolio →</a>
  <button class="btn-ghost" type="button" data-palette-open data-magnet>Search with ⌘K</button>
</div>
</header></article></main>
""" + foot()


def main():
    pages = [("index.html", build_home())]
    n = len(PROJECTS)
    for i, p in enumerate(PROJECTS):
        pages.append((f"{p['slug']}.html", build_case(p, PROJECTS[(i - 1) % n], PROJECTS[(i + 1) % n])))
    pages.append(("404.html", build_404()))

    for name, content in pages:
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(content)

    today = datetime.date.today().isoformat()
    sitemap = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for name, _ in pages:
        if name == "404.html":
            continue
        loc = url() if name == "index.html" else url(name)
        prio = "1.0" if name == "index.html" else "0.8"
        sitemap.append(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod>"
                       f"<changefreq>monthly</changefreq><priority>{prio}</priority></url>")
    sitemap.append(f"  <url><loc>{url('miqyas-demo/')}</loc><lastmod>{today}</lastmod>"
                   f"<changefreq>monthly</changefreq><priority>0.9</priority></url>")
    sitemap.append(f"  <url><loc>{url('links/')}</loc><lastmod>{today}</lastmod>"
                   f"<changefreq>monthly</changefreq><priority>0.7</priority></url>")
    sitemap.append("</urlset>")

    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap) + "\n")
    with open(os.path.join(HERE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + url("sitemap.xml") + "\n")
    with open(os.path.join(HERE, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    print(f"wrote {len(pages)} pages")

    # Cache-busting: stamp SHA-256 content hashes onto asset references
    def _ver(path):
        return hashlib.sha256(open(os.path.join(HERE, path), "rb").read()).hexdigest()[:8]

    assets = {p: _ver(p) for p in ("v2.css", "space.js", "v2.js") if os.path.exists(os.path.join(HERE, p))}
    for fpath in sorted(glob.glob(os.path.join(HERE, "*.html"))):
        if os.path.basename(fpath).startswith("google"):
            continue
        src = open(fpath, encoding="utf-8").read()
        out = src
        for a, h in assets.items():
            out = re.sub(r'(href|src)="%s(?:\?v=[0-9a-f]+)?"' % re.escape(a), r'\1="%s?v=%s"' % (a, h), out)
        if out != src:
            open(fpath, "w", encoding="utf-8").write(out)
    print("asset versions:", assets)


if __name__ == "__main__":
    main()
