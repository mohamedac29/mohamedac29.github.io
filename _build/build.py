# -*- coding: utf-8 -*-
"""Builds the static site in this folder. Run: python _build/build.py"""
import os, re, json, html

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.dirname(os.path.abspath(__file__))

_ab_path = os.path.join(BUILD, "abstracts.json")
ABSTRACTS = json.load(open(_ab_path, encoding="utf-8")) if os.path.exists(_ab_path) else {}

SHORT_VENUE = {
    "IEEE Transactions on Intelligent Transportation Systems": "IEEE T-ITS",
    "IEEE Transactions on Vehicular Technology": "IEEE TVT",
    "IEEE Transactions on Consumer Electronics": "IEEE T-CE",
    "IEEE Communications Letters": "IEEE COMML",
    "IEEE Geoscience and Remote Sensing Letters": "IEEE GRSL",
    "Journal of King Saud University – Computer and Information Sciences": "JKSU-CIS",
    "Engineering Applications of Artificial Intelligence": "EAAI",
    "Advanced Engineering Informatics": "Adv. Eng. Informatics",
    "Expert Systems with Applications": "ESWA",
    "Computer Vision and Image Understanding": "CVIU",
    "Sensors": "Sensors",
    "Wireless Communications and Mobile Computing": "WCMC",
    "arXiv preprint": "arXiv",
}

SITE = "https://mohamedac29.github.io"
NAME = "Mohammed A. M. Elhassan"
NAME_SHORT = "M. A. M. Elhassan"
EMAIL = "mohammedac29@zjnu.edu.cn"
SCHOLAR = "https://scholar.google.com/citations?user=5C0lOp4AAAAJ&hl=en"
ORCID = "https://orcid.org/0000-0003-3522-3055"
GITHUB = "https://github.com/mohamedac29"
LINKEDIN = "https://www.linkedin.com/in/mohammed-elhassan-87b76870/"
TWITTER = "https://twitter.com/Mhmd_Abdelrahim"

# --------------------------------------------------------------------------
# Icons (24x24 stroke)
# --------------------------------------------------------------------------
I = {
"mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="m3 7 9 6 9-6"/></svg>',
"doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>',
"cap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 9 12 4 2 9l10 5z"/><path d="M6 11.5V16c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5"/></svg>',
"gh": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.53 2.36 1.09 2.93.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.5 9.5 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg>',
"link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1.5 1.5"/><path d="M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1.5-1.5"/></svg>',
"arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>',
"pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
"code": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18-6-6 6-6M15 6l6 6-6 6"/></svg>',
"copy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>',
"cpu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="10" y="10" width="4" height="4"/><path d="M9 2v2M15 2v2M9 20v2M15 20v2M2 9h2M2 15h2M20 9h2M20 15h2"/></svg>',
"pulse": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 12h-4l-3 8-4-16-3 8H2"/></svg>',
"road": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 21 8 3M20 21 16 3M12 4v3M12 11v3M12 18v3"/></svg>',
"cam": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="6.5" width="19" height="13" rx="2.5"/><circle cx="12" cy="13" r="3.5"/><path d="M8.5 6.5 10 4h4l1.5 2.5"/></svg>',
"wifi": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5.5 5.5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1"/></svg>',
}

# --------------------------------------------------------------------------
# Publications (source: ORCID 0000-0003-3522-3055)
# --------------------------------------------------------------------------
def P(title, venue, year, month, doi, kind="journal", code=None, note=None,
      fig=None, figalt=None):
    return dict(title=title, venue=venue, year=year, month=month, doi=doi,
                kind=kind, code=code, note=note, fig=fig, figalt=figalt)

PUBS = [
P("CSNet: Cross-Stage Subtraction Network for Real-Time Semantic Segmentation in Autonomous Driving",
  "IEEE Transactions on Intelligent Transportation Systems", 2025, 3, "10.1109/TITS.2024.3519162",
  code="https://github.com/mohamedac29/CSNet",
  fig="assets/figures/csnet.jpg",
  figalt="CSNet architecture: encoder stages feed a cross-stage subtraction module, a semantic-guided context refinement block and a decoder with boundary and segmentation heads."),
P("Multi-Scale Generative Transformer-Based Primal-Dual PPO Framework for AAV-Aided Intelligent Transportation Networks",
  "IEEE Transactions on Intelligent Transportation Systems", 2026, 2, "10.1109/TITS.2025.3569621"),
P("Intelligent and Robust UAV-Aided Multiuser RIS Communication Technique With Jittering UAV and Imperfect Hardware Constraints",
  "IEEE Transactions on Vehicular Technology", 2023, 8, "10.1109/TVT.2023.3255309"),
P("A Unified Generative Framework for Channel Prediction in Coexisting Terrestrial and Non-Terrestrial Networks",
  "IEEE Transactions on Vehicular Technology", 2026, 7, "10.1109/TVT.2026.3662199"),
P("Quantum-Enhanced Multi-RIS-Empowered Consumer Electronics mmWave IoT NOMA Networks",
  "IEEE Transactions on Consumer Electronics", 2026, 1, "10.1109/TCE.2026.3687145"),
P("Discrete Softmax Policy Gradient for Statistical QoS Provisioning in RIS-Aided Holographic MIMO Networks",
  "IEEE Communications Letters", 2025, 9, "10.1109/LCOMM.2025.3600872"),
P("VDXNet: A Novel Lightweight Deep Learning Model for Vehicle Detection With Aerial Images",
  "IEEE Geoscience and Remote Sensing Letters", 2025, 4, "10.1109/LGRS.2025.3558423"),
P("TSPFusion: Tri-stream and prototype network for learning detail-semantic fusion in medical image segmentation",
  "Journal of King Saud University – Computer and Information Sciences", 2026, 9, "10.1007/s44443-026-01107-5",
  fig="assets/figures/tspfusion.jpg",
  figalt="TSPFusion overview: the tri-stream prototype fusion module, pyramid context decoder and efficient segmentation head with auxiliary supervision."),
P("Spatial Frequency Guidance Network for real-time lung computed tomography image segmentation",
  "Engineering Applications of Artificial Intelligence", 2026, 2, "10.1016/j.engappai.2025.113701",
  fig="assets/figures/sfgnet.jpg",
  figalt="SFGNet overview: stage feature refinement modules linked by stage-link fusion units, a multi-scale feature interaction decoder, and the training/inference variants of each block."),
P("Real-time medical image segmentation via attentive atrous pyramid network",
  "Engineering Applications of Artificial Intelligence", 2025, 12, "10.1016/j.engappai.2025.112471"),
P("Advancing road safety: A lightweight feature fusion model for robust road crack segmentation",
  "Advanced Engineering Informatics", 2025, 5, "10.1016/j.aei.2025.103262"),
P("Real-time semantic segmentation for autonomous driving: A review of CNNs, Transformers, and Beyond",
  "Journal of King Saud University – Computer and Information Sciences", 2024, 12, "10.1016/j.jksuci.2024.102226",
  code="https://github.com/mohamedac29/Real-time-Semantic-Segmentation-Survey"),
P("Deep learning-based smoker classification and detection: An overview and evaluation",
  "Expert Systems with Applications", 2025, 4, "10.1016/j.eswa.2024.126208"),
P("P2AT: Pyramid pooling axial transformer for real-time semantic segmentation",
  "Expert Systems with Applications", 2024, 12, "10.1016/j.eswa.2024.124610",
  fig="assets/figures/p2at.jpg",
  figalt="P2AT architecture: a transformer branch combined with a pyramid pooling encoder, bidirectional fusion, global context enhancement and feature refinement."),
P("DSANet: Dilated spatial attention for real-time semantic segmentation in urban street scenes",
  "Expert Systems with Applications", 2021, 11, "10.1016/j.eswa.2021.115090",
  code="https://github.com/mohamedac29/DSANet"),
P("SimpleCut: A simple and strong 2D model for multi-person pose estimation",
  "Computer Vision and Image Understanding", 2022, 9, "10.1016/j.cviu.2022.103509"),
P("Real-Time Human Recognition at Night via Integrated Face and Gait Recognition Technologies",
  "Sensors", 2021, 6, "10.3390/s21134323"),
P("PPANet: Point-Wise Pyramid Attention Network for Semantic Segmentation",
  "Wireless Communications and Mobile Computing", 2021, 1, "10.1155/2021/5563875"),
P("SPFNet: Subspace Pyramid Fusion Network for Semantic Segmentation",
  "arXiv preprint", 2022, 4, "10.48550/arXiv.2204.01278", kind="preprint",
  code="https://github.com/mohamedac29/SPFNet"),
P("S2-FPN: Scale-ware Strip Attention Guided Feature Pyramid Network for Real-time Semantic Segmentation",
  "arXiv preprint", 2022, 6, "10.48550/arXiv.2206.07298", kind="preprint"),
]

SELECTED = [
 "CSNet: Cross-Stage Subtraction",
 "TSPFusion: Tri-stream",
 "Spatial Frequency Guidance",
 "P2AT: Pyramid pooling",
 "SimpleCut: A simple",
 "Real-time medical image segmentation via attentive",
]

MONTHS = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}

# newest first, month-accurate
PUBS.sort(key=lambda p: (p["year"], p["month"]), reverse=True)

# attach abstracts / full author lists where Semantic Scholar knew the DOI
for p in PUBS:
    rec = ABSTRACTS.get(p["doi"]) or {}
    p["abstract"] = (rec.get("abstract") or "").strip()
    p["author_list"] = [a.get("name", "").strip() for a in (rec.get("authors") or [])]


def is_me(name):
    low = name.lower()
    return "elhassan" in low or "abdelrahim" in low


def figure_html(p, cls="pub__figure"):
    if not p.get("fig"):
        return ""
    return """
            <a class="%s" href="%s" target="_blank" rel="noopener" title="Open the figure full size">
              <img src="%s" alt="%s" loading="lazy" width="640" height="360">
            </a>""" % (cls, p["fig"], p["fig"], html.escape(p.get("figalt") or "", quote=True))


def authors_short(p, limit=3):
    names = p.get("author_list") or []
    if not names:
        return "<b>%s</b> et al." % NAME_SHORT
    head = names[:limit]
    tail = " et al." if len(names) > limit else ""
    return ", ".join("<b>%s</b>" % html.escape(n) if is_me(n) else html.escape(n) for n in head) + tail


def authors_html(p):
    names = p.get("author_list") or []
    if not names:
        return "<b>%s</b> et al." % NAME_SHORT
    out = []
    for n in names:
        out.append("<b>%s</b>" % html.escape(n) if is_me(n) else html.escape(n))
    return ", ".join(out)


def slug(t):
    return re.sub(r"[^a-z0-9]+", "", t.lower())[:14]


def bibtex(p):
    key = "elhassan%d%s" % (p["year"], slug(p["title"]))
    authors = NAME_SHORT + " and others"
    if p["kind"] == "preprint":
        return ("@misc{%s,\n  author       = {%s},\n  title        = {%s},\n"
                "  year         = {%d},\n  eprinttype   = {arXiv},\n  doi          = {%s},\n"
                "  url          = {https://doi.org/%s}\n}") % (
            key, authors, p["title"], p["year"], p["doi"], p["doi"])
    return ("@article{%s,\n  author       = {%s},\n  title        = {%s},\n"
            "  journal      = {%s},\n  year         = {%d},\n  doi          = {%s},\n"
            "  url          = {https://doi.org/%s}\n}") % (
        key, authors, p["title"], p["venue"], p["year"], p["doi"], p["doi"])


def pub_row(p, show_year=True):
    doi_url = "https://doi.org/" + p["doi"]
    badge = "Preprint" if p["kind"] == "preprint" else "Journal"
    links = ['<a class="chip-link" href="%s" target="_blank" rel="noopener">DOI %s</a>' % (doi_url, I["arrow"].replace("<svg", '<svg width="12" height="12"').replace('class="', 'class="chip-ic '))]
    links.append('<button class="chip-link" type="button" data-bib="%s">%s<span>BibTeX</span></button>'
                 % (html.escape(bibtex(p), quote=True), I["copy"].replace("<svg", '<svg width="12" height="12"')))
    if p["code"]:
        links.append('<a class="chip-link" href="%s" target="_blank" rel="noopener">%sCode</a>'
                     % (p["code"], I["code"].replace("<svg", '<svg width="12" height="12"')))
    year_cell = '<div class="pub__year">%d</div>' % p["year"] if show_year else ""
    return """
        <article class="pub%(cls)s">
          %(year)s
          <div class="pub__body%(figcls)s">%(figure)s
            <div class="pub__text">
              <h3 class="pub__title"><a href="%(url)s" target="_blank" rel="noopener">%(title)s</a></h3>
              <p class="pub__authors">%(authors)s</p>
              <p class="pub__meta"><span class="venue">%(venue)s</span><span class="pub__date">%(month)s %(yearnum)d</span></p>
            </div>
          </div>
          <div class="pub__links">%(links)s</div>
        </article>""" % dict(
        cls="" if show_year else " pub--noyear", year=year_cell,
        figcls=" pub__body--fig" if p.get("fig") else "", figure=figure_html(p), url=doi_url, title=p["title"],
        name=NAME_SHORT, authors=authors_short(p), venue=p["venue"], badge=badge, month=MONTHS.get(p["month"], ""),
        yearnum=p["year"], links="".join(links))


def cv_pub(p):
    return "<li>%s <em>%s</em> (%d). doi:%s</li>" % (p["title"], p["venue"], p["year"],
                                                     '<a href="https://doi.org/%s">%s</a>' % (p["doi"], p["doi"]))


def icon12(name):
    return I[name].replace("<svg", '<svg width="12" height="12"', 1)


SHOW_ABS = os.environ.get("NO_ABS") != "1"


def paper_card(p, idx):
    doi_url = "https://doi.org/" + p["doi"]
    short = SHORT_VENUE.get(p["venue"], p["venue"])
    kind = "Preprint" if p["kind"] == "preprint" else ""
    abs_id = "abs-%d" % idx

    # single-line attribute: newlines are escaped and restored by main.js on copy
    bib_attr = html.escape(bibtex(p).replace("\n", "\\n"), quote=True)

    links = ['<a class="chip-link" href="%s" target="_blank" rel="noopener">Paper %s</a>'
             % (doi_url, icon12("arrow"))]
    if p["abstract"] and SHOW_ABS:
        links.append('<button class="chip-link" type="button" data-toggle="%s" '
                     'aria-expanded="false" aria-controls="%s"><span>Abstract</span></button>'
                     % (abs_id, abs_id))
    if p["code"]:
        links.append('<a class="chip-link" href="%s" target="_blank" rel="noopener">%sCode</a>'
                     % (p["code"], icon12("code")))
    links.append('<button class="chip-link" type="button" data-bib="%s">%s<span>BibTeX</span></button>'
                 % (bib_attr, icon12("copy")))

    abstract = ""
    if p["abstract"] and SHOW_ABS:
        abstract = """
        <div class="pub__abstract" id="%s" hidden>
          <p>%s</p>
        </div>""" % (abs_id, html.escape(p["abstract"]))

    return """
        <article class="pub" data-pub-year="%(year)d">
          <div class="pub__year">%(year)d</div>
          <div class="pub__body%(figcls)s">%(figure)s
            <div class="pub__text">
              <h3 class="pub__title"><a href="%(url)s" target="_blank" rel="noopener">%(title)s</a></h3>
              <p class="pub__authors">%(authors)s</p>
              <p class="pub__meta"><span class="venue">%(short)s</span><span class="pub__date">%(month)s %(year)d</span>%(kind)s</p>%(abstract)s
            </div>
          </div>
          <div class="pub__links">%(links)s</div>
        </article>""" % dict(
        year=p["year"], url=doi_url, title=p["title"], authors=authors_html(p),
        figcls=" pub__body--fig" if p.get("fig") else "", figure=figure_html(p),
        short=short, month=MONTHS.get(p["month"], ""),
        kind=' <span class="venue venue--soft">%s</span>' % kind if kind else "",
        abstract=abstract, links="".join(links))


# --------------------------------------------------------------------------
# Page chrome
# --------------------------------------------------------------------------
NAV = [("index.html#research", "Research", "research"),
       ("publications.html", "Publications", "publications"),
       ("blog.html", "Writing", "writing"),
       ("cv.html", "CV", "cv"),
       ("index.html#contact", "Contact", "contact")]

JSONLD = """{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "%(name)s",
  "alternateName": ["Mohammed Abdelrahim"],
  "jobTitle": "Researcher",
  "affiliation": { "@type": "Organization", "name": "Xiamen Xianyue Hospital" },
  "url": "%(site)s/",
  "image": "%(site)s/assets/profile.jpg",
  "email": "mailto:%(email)s",
  "alumniOf": [
    { "@type": "CollegeOrUniversity", "name": "Xiamen University" },
    { "@type": "CollegeOrUniversity", "name": "University of Gezira" }
  ],
  "knowsAbout": ["Real-time semantic segmentation", "Medical image analysis", "Animal behaviour analysis", "Computer vision"],
  "sameAs": ["%(scholar)s", "%(orcid)s", "%(gh)s", "%(li)s"]
}""" % dict(name=NAME, site=SITE, email=EMAIL, scholar=SCHOLAR, orcid=ORCID, gh=GITHUB, li=LINKEDIN)


def head(title, desc, canonical, active, prefix=""):
    nav_html = []
    for href, label, key in NAV:
        cls = ' class="btn-cv"' if key == "cv" else ""
        cur = ' aria-current="page"' if key == active else ""
        nav_html.append('<a href="%s%s"%s%s>%s</a>' % (prefix, href, cls, cur, label))
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="author" content="%(name)s">
<link rel="canonical" href="%(canonical)s">
<meta name="theme-color" content="#fbfbf9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0c1017" media="(prefers-color-scheme: dark)">

<meta property="og:type" content="website">
<meta property="og:site_name" content="%(name)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canonical)s">
<meta property="og:image" content="%(site)s/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@Mhmd_Abdelrahim">

<link rel="icon" href="%(prefix)sassets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="%(prefix)sassets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%(prefix)scss/style.css">
<script type="application/ld+json">%(jsonld)s</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="%(prefix)sindex.html">
      <span class="brand__mark" aria-hidden="true">ME</span>
      <span class="brand__name">%(name)s</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span class="nav-toggle__bars" aria-hidden="true"><span></span><span></span><span></span></span>
      Menu
    </button>
    <nav class="nav" id="site-nav" aria-label="Primary">
      %(nav)s
    </nav>
  </div>
</header>
""" % dict(title=title, desc=desc, canonical=canonical, name=NAME, site=SITE,
           jsonld=JSONLD, nav="\n      ".join(nav_html), prefix=prefix)


def footer(prefix=""):
    return """
<footer class="site-footer">
  <div class="wrap">
    <div class="footer__inner">
      <div>
        <p class="footer__name">%(name)s</p>
        <p style="margin:0;max-width:40ch">Real-time computer vision for medical imaging,
        animal behaviour and autonomous driving. Researcher at Xiamen Xianyue Hospital.</p>
      </div>
      <nav class="footer__links" aria-label="Elsewhere">
        <a href="%(scholar)s" target="_blank" rel="noopener">Google Scholar</a>
        <a href="%(orcid)s" target="_blank" rel="noopener">ORCID</a>
        <a href="%(gh)s" target="_blank" rel="noopener">GitHub</a>
        <a href="%(li)s" target="_blank" rel="noopener">LinkedIn</a>
        <a href="mailto:%(email)s">Email</a>
      </nav>
    </div>
    <div class="footer__legal">
      <span>&copy; <span data-year>2026</span> %(name)s. All rights reserved.</span>
      <span>Built with plain HTML and CSS &middot; <a href="%(prefix)scv.html">Curriculum vitae</a></span>
    </div>
  </div>
</footer>
<script src="%(prefix)sjs/main.js" defer></script>
</body>
</html>
""" % dict(name=NAME, scholar=SCHOLAR, orcid=ORCID, gh=GITHUB, li=LINKEDIN, email=EMAIL, prefix=prefix)

RESEARCH_CARDS = [
 (I["cpu"], "Real-time semantic segmentation",
  "Efficient convolution, attention and pyramid-fusion blocks that fit a segmentation model into a few milliseconds per frame.",
  ["DSANet", "CSNet", "P2AT"]),
 (I["pulse"], "Medical image analysis",
  "Detail\u2013semantic fusion and frequency-domain guidance for lung CT and other clinical scans.",
  ["SFGNet", "AAPNet", "TSPFusion"]),
 (I["cam"], "Animal behaviour analysis",
  "Applying video models to animal behaviour: detecting and classifying behaviour from recordings.",
  ["Video models", "Behaviour"]),
]

NEWS = [
 ("Sep 2026", "🎉 <em>TSPFusion</em> published in the Journal of King Saud University – Computer and Information Sciences, on detail–semantic fusion for medical image segmentation."),
 ("Jul 2026", "🎉 New paper in <em>IEEE Transactions on Vehicular Technology</em> on generative channel prediction for terrestrial and non-terrestrial networks."),
 ("Feb 2026", "🎉 Two papers out: <em>Spatial Frequency Guidance Network</em> for real-time lung CT segmentation (EAAI), and a primal–dual PPO framework for AAV-aided transportation networks (IEEE T-ITS)."),
 ("Jan 2026", "🎉 <em>Quantum-enhanced multi-RIS mmWave NOMA</em> published in IEEE Transactions on Consumer Electronics."),
 ("Dec 2025", "🎉 <em>Real-time medical image segmentation via attentive atrous pyramid network</em> appears in Engineering Applications of Artificial Intelligence."),
 ("Sep 2025", "🎉 Discrete softmax policy gradient for statistical QoS provisioning in RIS-aided holographic MIMO networks, in IEEE Communications Letters."),
 ("May 2025", "🎉 Lightweight feature-fusion model for road-crack segmentation published in Advanced Engineering Informatics."),
 ("Apr 2025", "🎉 <em>VDXNet</em>, a lightweight detector for vehicles in aerial imagery, published in IEEE Geoscience and Remote Sensing Letters."),
 ("Apr 2025", "🎉 Overview and evaluation of deep learning for smoker classification and detection, in Expert Systems with Applications."),
 ("Jun 2025", "🏥 Joined <em>Xiamen Xianyue Hospital</em> as a researcher, after completing my postdoc at Zhejiang Normal University."),
 ("Mar 2025", "🎉 <em>CSNet</em> published in IEEE T-ITS — code released on GitHub."),
 ("Dec 2024", "🎉 Two papers: the review <em>Real-time semantic segmentation for autonomous driving</em> (JKSU-CIS) and <em>P²AT</em> (Expert Systems with Applications)."),
 ("Aug 2023", "🎉 Intelligent and robust UAV-aided multiuser RIS communication, in IEEE Transactions on Vehicular Technology."),
]

NEWS_VISIBLE = 6

PROJECTS = [
 ("SPFNet", "https://github.com/mohamedac29/SPFNet",
  "Subspace pyramid fusion network for semantic segmentation, with training and evaluation code.", "Python · PyTorch"),
 ("Real-time-Semantic-Segmentation-Survey", "https://github.com/mohamedac29/Real-time-Semantic-Segmentation-Survey",
  "A curated survey of real-time semantic segmentation methods for autonomous driving.", "Python"),
 ("CSNet", "https://github.com/mohamedac29/CSNet",
  "Cross-stage subtraction network for real-time segmentation in autonomous driving.", "Python"),
 ("DSANet", "https://github.com/mohamedac29/DSANet",
  "Dilated spatial attention for real-time segmentation in urban street scenes.", "Python"),
 ("SSNet", "https://github.com/mohamedac29/SSNet",
  "Semantic-aware skip connections for real-time pavement-crack segmentation.", "Python"),
 ("DriveGuard", "https://github.com/mohamedac29/DriveGuard",
  "Object detection for safe autonomous driving.", "JavaScript"),
]

FACTS = [("20", "Peer-reviewed papers"), ("12", "Journals"),
         ("5", "Open-source models"), ("Xiamen, CN", "Based in")]


def render(tpl, **kw):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: str(kw[m.group(1)]), tpl)


# --------------------------------------------------------------------------
# index.html
# --------------------------------------------------------------------------
def build_index():
    sel = [p for p in PUBS if any(p["title"].startswith(s) for s in SELECTED)]
    sel.sort(key=lambda p: (p["year"], p["month"]), reverse=True)
    sel_html = "\n".join(pub_row(p) for p in sel)

    cards = "\n".join("""
        <article class="card reveal">
          <span class="card__icon">%s</span>
          <h3>%s</h3>
          <p>%s</p>
          <div class="card__tags">%s</div>
        </article>""" % (ic, t, d, "".join("<span>%s</span>" % x for x in tags))
        for ic, t, d, tags in RESEARCH_CARDS)

    news = "\n".join("""
        <div class="news__item%s">
          <div class="news__date">%s</div>
          <p>%s</p>
        </div>""" % (" is-hidden" if i >= NEWS_VISIBLE else "", d, t)
        for i, (d, t) in enumerate(NEWS))
    older = len(NEWS) - NEWS_VISIBLE
    news_more = ('<button class="btn news__more" type="button" data-news-more>'
                 'Show %d older updates</button>' % older) if older > 0 else ""

    projects = "\n".join("""
        <a class="project reveal" href="%s" target="_blank" rel="noopener">
          <span class="project__name">%s %s</span>
          <p>%s</p>
          <span class="project__lang">%s</span>
        </a>""" % (url, name, I["arrow"].replace("<svg", '<svg width="14" height="14"'), desc, lang)
        for name, url, desc, lang in PROJECTS)

    facts = "\n".join("""
          <div class="fact"><dt>%s</dt><dd>%s</dd></div>""" % (k, v) for k, v in FACTS)

    body = """
<main id="main">
  <section class="hero">
    <div class="wrap hero__inner">
      <div>
        <p class="eyebrow">Researcher · Xiamen Xianyue Hospital</p>
        <h1>Mohammed A. M.<br><span class="thin">Elhassan</span></h1>
        <p class="hero__tagline">Teaching machines to see at <em>driving speed</em>.</p>
        <p class="lede">I design segmentation models that run in milliseconds, and apply them to road
          scenes, medical scans and, most recently, animal behaviour.</p>

        <div class="hero__actions">
          <a class="btn btn--primary" href="publications.html">Publications {{arrow}}</a>
          <a class="btn" href="cv.html">{{doc}}Curriculum vitae</a>
          <a class="btn" href="{{scholar}}" target="_blank" rel="noopener">Google Scholar</a>
          <a class="btn" href="mailto:{{email}}">{{mail}}Email</a>
        </div>

        <div class="hero__keywords">
          <span>Real-time segmentation</span>
          <span>Medical imaging</span>
          <span>Animal behaviour</span>
          <span>Autonomous driving</span>
        </div>
      </div>

      <div class="hero__portrait">
        <div class="portrait-frame">
          <div class="portrait-fallback" aria-hidden="true"><div><span>ME</span><small>Mohammed A. M. Elhassan</small></div></div>
          <img src="assets/profile.jpg" alt="Portrait of Mohammed A. M. Elhassan" width="640" height="800"
               onerror="this.style.display='none'">
        </div>
        <p class="hero__meta">{{pin}} Xiamen, Fujian, China</p>
      </div>
    </div>
  </section>

  <section class="facts" aria-label="At a glance">
    <div class="wrap facts__inner">%s
    </div>
  </section>

  <section class="section" id="about">
    <div class="wrap">
      <div class="section__head">
        <div>
          <span class="section__label"><b>01</b>About</span>
          <h2>Biography</h2>
        </div>
      </div>
      <div class="about__grid">
        <div class="prose">
          <p>I am a researcher at <strong>Xiamen Xianyue Hospital</strong>, working on real-time
             computer vision. Most of my work is semantic segmentation under a latency budget:
             designing networks that stay accurate when they only get a few milliseconds per frame.</p>
          <p>I started with road scenes. DSANet, CSNet and P²AT are lightweight segmentation
             models from that period, evaluated on Cityscapes and CamVid. I then moved to medical
             images, where the same latency constraint decides whether a model can be used at all:
             SFGNet targets lung CT, AAPNet is a more general real-time model for clinical scans,
             and TSPFusion works on detail–semantic fusion. My current project applies video
             models to animal behaviour.</p>
          <p>Before computer vision I trained as a chemical engineer: a B.Sc. at the University of
             Gezira (2012) and an M.Eng. at Xiamen University (2015). I stayed at Xiamen University
             for a Ph.D. in the School of Informatics, in the Hybrid Science Lab, then spent a
             postdoctoral period at Zhejiang Normal University, which I finished in 2025.</p>
          <p>My papers have appeared in <em>IEEE Transactions on Intelligent Transportation
             Systems</em>, <em>Engineering Applications of Artificial Intelligence</em> and
             <em>Expert Systems with Applications</em>, among others. Code for several of the models
             is on GitHub.</p>
        </div>
        <aside class="affil reveal">
          <h3>Affiliations</h3>
          <ul>
            <li><strong>Xiamen Xianyue Hospital</strong><span>Researcher · since 2025</span></li>
            <li><strong>Zhejiang Normal University</strong><span>Postdoctoral Fellow · completed</span></li>
            <li><strong>Xiamen University</strong><span>Ph.D., School of Informatics · Hybrid Science Lab</span></li>
            <li><strong>Xiamen University</strong><span>M.Eng., Chemical Engineering · 2015</span></li>
            <li><strong>University of Gezira</strong><span>B.Sc., Chemical Engineering and Technology · 2012</span></li>
          </ul>
        </aside>
      </div>
    </div>
  </section>

  <section class="section section--tint" id="research">
    <div class="wrap">
      <div class="section__head">
        <div>
          <span class="section__label"><b>02</b>Research</span>
          <h2>What I work on</h2>
        </div>
      </div>
      <div class="cards">%s
      </div>
    </div>
  </section>

  <section class="section" id="publications">
    <div class="wrap">
      <div class="section__head">
        <div>
          <span class="section__label"><b>03</b>Selected publications</span>
          <h2>Recent papers</h2>
        </div>
        <a class="section__link" href="publications.html">All 20 publications →</a>
      </div>
      <div class="pub-list">%s
      </div>
    </div>
  </section>

  <section class="section section--tint" id="news">
    <div class="wrap">
      <div class="section__head">
        <div>
          <span class="section__label"><b>04</b>News</span>
          <h2>Updates</h2>
        </div>
      </div>
      <div class="news">%s
      </div>
      %s
    </div>
  </section>

  <section class="section" id="code">
    <div class="wrap">
      <div class="section__head">
        <div>
          <span class="section__label"><b>05</b>Code</span>
          <h2>Open-source models</h2>
        </div>
        <a class="section__link" href="{{github}}" target="_blank" rel="noopener">GitHub profile →</a>
      </div>
      <div class="cards cards--projects">%s
      </div>
    </div>
  </section>

  <section class="section" id="contact">
    <div class="wrap">
      <div class="contact reveal">
        <div>
          <span class="section__label"><b>06</b>Contact</span>
          <h2>Let’s work together</h2>
          <p>I am open to collaborations on real-time perception, medical imaging and animal behaviour
             analysis, and happy to share code, data or preprints on request.</p>
        </div>
        <div class="contact__actions">
          <div class="hero__actions" style="margin:0">
            <a class="btn btn--primary" href="mailto:{{email}}">{{mail}}Send an email</a>
            <a class="btn" href="{{scholar}}" target="_blank" rel="noopener">Google Scholar</a>
          </div>
          <p class="contact__mail"><a href="mailto:{{email}}">{{email}}</a></p>
        </div>
      </div>
    </div>
  </section>
</main>
""" % (facts, cards, sel_html, news, news_more, projects)

    body = body.replace("%s" % GITHUB, GITHUB)
    body = render(body, arrow=I["arrow"], doc=I["doc"], scholar=SCHOLAR, email=EMAIL,
                  mail=I["mail"], pin=I["pin"], github=GITHUB)

    page = render(head("Mohammed A. M. Elhassan — Real-time computer vision",
                       "Researcher at Xiamen Xianyue Hospital working on real-time computer vision for "
                       "medical imaging, animal behaviour analysis and autonomous driving perception.",
                       SITE + "/", "about"), ) + body + render(footer())
    return page


def build_publications():
    years = sorted({p["year"] for p in PUBS}, reverse=True)
    total = len(PUBS)
    chips = ['<button class="filter" type="button" data-filter="all" aria-pressed="true">'
             'All <span>%d</span></button>' % total]
    for y in years:
        n = sum(1 for p in PUBS if p["year"] == y)
        chips.append('<button class="filter" type="button" data-filter="%d" aria-pressed="false">'
                     '%d <span>%d</span></button>' % (y, y, n))

    cards = "\n".join(paper_card(p, i) for i, p in enumerate(PUBS))
    n_abs = sum(1 for p in PUBS if p["abstract"])

    body = """
<main id="main">
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Publications</p>
      <h1>Peer-reviewed papers</h1>
      <p>Twenty papers on real-time computer vision — autonomous driving perception, medical image
         analysis and animal behaviour — 2021–2026. Expand a paper to read its abstract where available;
         the full record is also on
         <a href="%s" target="_blank" rel="noopener">Google Scholar</a> and
         <a href="%s" target="_blank" rel="noopener">ORCID</a>.</p>
    </div>
  </header>

  <section class="section" style="padding-top:2.25rem">
    <div class="wrap">
      <div class="filters" role="group" aria-label="Filter publications by year">
        <span class="filters__label">Year</span>
        %s
      </div>
      <div class="papers">%s
      </div>
      <p class="papers__empty" hidden>Nothing published in that year.</p>
    </div>
  </section>
</main>
""" % (SCHOLAR, ORCID, "".join(chips), cards)

    return render(head("Publications — Mohammed A. M. Elhassan",
                       "Peer-reviewed publications of Mohammed A. M. Elhassan: real-time semantic segmentation, "
                       "medical image segmentation and learning-based wireless networks, 2021–2026.",
                       SITE + "/publications.html", "publications")) + body + render(footer())


def build_cv():
    edu = [
        ("", "Ph.D., Informatics", "Xiamen University — School of Informatics (Hybrid Science Lab), Xiamen, China",
         "Real-time semantic segmentation and its applications in driving perception and medical imaging."),
        ("2015", "M.Eng., Chemical Engineering", "Xiamen University, Xiamen, China", ""),
        ("2012", "B.Sc., Chemical Engineering and Technology", "University of Gezira, Wad Madani, Sudan", ""),
    ]
    appts = [
        ("2025 \u2013", "Researcher", "Xiamen Xianyue Hospital, Xiamen, China",
         "Real-time computer vision for clinical imaging and animal behaviour analysis."),
        ("\u2013 2025", "Postdoctoral Fellow", "Zhejiang Normal University, Jinhua, China",
         "Deep learning for computer vision and intelligent transportation systems."),
        ("", "Doctoral Researcher", "Hybrid Science Lab, School of Informatics, Xiamen University, China",
         "Designed real-time semantic segmentation architectures for autonomous driving perception."),
    ]

    def entry(when, title, org, desc):
        d = '<p>%s</p>' % desc if desc else ""
        return """
        <div class="entry">
          <div class="entry__when">%s</div>
          <div class="entry__what">
            <h3>%s</h3>
            <p class="org">%s</p>
            %s
          </div>
        </div>""" % (when, title, org, d)

    edu_html = "".join(entry(*e) for e in edu)
    appt_html = "".join(entry(*a) for a in appts)
    pubs_html = "\n".join("          " + cv_pub(p) for p in PUBS)
    sw = "\n".join('          <a class="tag" href="%s" target="_blank" rel="noopener">%s</a>' % (url, name)
                  for name, url, _, _ in PROJECTS if name != "DriveGuard")

    body = """
<main id="main">
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Curriculum vitae</p>
      <h1>Mohammed A. M. Elhassan</h1>
      <p class="page-meta">
        <span>Researcher, Xiamen Xianyue Hospital</span>
        <span>Xiamen, Fujian, China</span>
        <a href="mailto:%s">Email</a>
        <a href="%s" target="_blank" rel="noopener">Google Scholar</a>
        <a href="%s" target="_blank" rel="noopener">ORCID</a>
      </p>
      <div class="page-head__actions">
        <a class="btn btn--primary" href="assets/cv.pdf" download>Download PDF</a>
        <a class="btn" href="mailto:%s">Email</a>
      </div>
    </div>
  </header>

  <div class="wrap cv-grid">
    <nav class="cv-side no-print" aria-label="CV sections">
      <a href="#cv-education">Education</a>
      <a href="#cv-appointments">Appointments</a>
      <a href="#cv-publications">Publications</a>
      <a href="#cv-software">Software</a>
      <a href="#cv-skills">Skills</a>
    </nav>

    <div>
      <section class="cv-block" id="cv-education">
        <h2>Education</h2>%s
      </section>

      <section class="cv-block" id="cv-appointments">
        <h2>Appointments</h2>%s
      </section>

      <section class="cv-block" id="cv-publications">
        <h2>Publications</h2>
        <ol class="cv-pubs">%s
        </ol>
      </section>

      <section class="cv-block" id="cv-software">
        <h2>Open-source software</h2>
        <div class="tag-list">%s
        </div>
      </section>

      <section class="cv-block" id="cv-skills">
        <h2>Skills</h2>
        <div class="tag-list">
          <span class="tag">Python</span><span class="tag">PyTorch</span><span class="tag">OpenCV</span>
          <span class="tag">NumPy</span><span class="tag">LaTeX</span><span class="tag">Git</span>
          <span class="tag">Semantic segmentation</span><span class="tag">Medical image analysis</span>
          <span class="tag">Model compression</span><span class="tag">Animal behaviour</span>
        </div>
      </section>
    </div>
  </div>
</main>
""" % (EMAIL, SCHOLAR, ORCID, EMAIL, edu_html, appt_html, pubs_html, sw)

    return render(head("CV — Mohammed A. M. Elhassan",
                       "Curriculum vitae of Mohammed A. M. Elhassan: education, appointments, publications, "
                       "open-source software and skills.",
                       SITE + "/cv.html", "cv")) + body + render(footer())


def build_404():
    body = """
<main id="main">
  <section class="section" style="padding-block:clamp(4rem,10vw,7rem)">
    <div class="wrap" style="max-width:44rem">
      <p class="eyebrow">404</p>
      <h1 style="font-size:var(--step-3)">That page has been moved or never existed</h1>
      <p class="lede">The address you followed isn’t on this site. The publications, CV and
         research pages are still here.</p>
      <div class="hero__actions">
        <a class="btn btn--primary" href="index.html">Back to home</a>
        <a class="btn" href="publications.html">Publications</a>
      </div>
    </div>
  </section>
</main>"""
    return render(head("Page not found — Mohammed A. M. Elhassan",
                       "The requested page could not be found.", SITE + "/404.html", "")) + body + render(footer())


# --------------------------------------------------------------------------
if __name__ == "__main__":
    files = {
        "index.html": build_index(),
        "publications.html": build_publications(),
        "cv.html": build_cv(),
        "404.html": build_404(),
    }
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print("wrote", name, len(content), "bytes")
