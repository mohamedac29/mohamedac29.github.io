# -*- coding: utf-8 -*-
"""Render Markdown posts in posts/ into blog/ pages, plus the index, RSS and sitemap.

Usage:  py _build/blog.py
"""
import os, re, html, datetime, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from build import head, footer, render, SITE, NAME  # noqa: E402

POSTS_DIR = os.path.join(ROOT, "posts")
BLOG_DIR = os.path.join(ROOT, "blog")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# --------------------------------------------------------------- markdown --
def _inline(text):
    s = html.escape(text, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img src="\2" alt="\1" loading="lazy">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_to_html(md):
    lines = md.replace("\r\n", "\n").split("\n")
    out, i = [], 0

    def is_block_start(line):
        return bool(re.match(r"^\s*(#{1,6}\s|```|\>|\- |\d+\. |---+\s*$|\|)", line))

    while i < len(lines):
        line = lines[i]

        if not line.strip():
            i += 1
            continue

        # fenced code
        m = re.match(r"^```(\w*)\s*$", line)
        if m:
            lang = m.group(1)
            i += 1
            buf = []
            while i < len(lines) and not re.match(r"^```\s*$", lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = ' class="language-%s"' % lang if lang else ""
            out.append("<pre><code%s>%s</code></pre>" % (cls, html.escape("\n".join(buf))))
            continue

        # headings
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            level = min(len(m.group(1)) + 1, 6)   # page owns <h1>
            out.append("<h%d>%s</h%d>" % (level, _inline(m.group(2).strip()), level))
            i += 1
            continue

        # horizontal rule
        if re.match(r"^-{3,}\s*$", line):
            out.append("<hr>")
            i += 1
            continue

        # blockquote
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip(">").strip())
                i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % _inline(" ".join(buf)))
            continue

        # table
        if line.strip().startswith("|") and i + 1 < len(lines) and re.match(
                r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            def cells(row):
                return [c.strip() for c in row.strip().strip("|").split("|")]
            head_cells = cells(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            out.append("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (
                "".join("<th>%s</th>" % _inline(c) for c in head_cells),
                "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % _inline(c) for c in r) for r in rows)))
            continue

        # lists
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % _inline(t) for t in items), tag))
            continue

        # paragraph
        buf = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not is_block_start(lines[i]):
            buf.append(lines[i])
            i += 1
        out.append("<p>%s</p>" % _inline(" ".join(b.strip() for b in buf)))

    return "\n".join(out)


# ------------------------------------------------------------- front matter --
def parse_post(path):
    raw = open(path, encoding="utf-8").read()
    meta, body = {}, raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", raw, re.S)
    if m:
        for line in m.group(1).split("\n"):
            if ":" not in line:
                continue
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                v = [t.strip().strip("'\"") for t in v[1:-1].split(",") if t.strip()]
            meta[k.strip()] = v
        body = m.group(2)

    slug = os.path.splitext(os.path.basename(path))[0]
    date = meta.get("date", "")
    words = len(re.findall(r"\w+", body))
    return dict(slug=slug, path=path, meta=meta, body=body,
                title=meta.get("title", slug), date=date,
                summary=meta.get("summary", ""), tags=meta.get("tags", []),
                draft=str(meta.get("draft", "")).lower() == "true",
                minutes=max(1, round(words / 220)))


def pretty_date(iso):
    try:
        d = datetime.date.fromisoformat(iso)
        return "%d %s %d" % (d.day, MONTHS[d.month - 1], d.year)
    except Exception:
        return iso


# ------------------------------------------------------------------ rendering --
def post_page(p):
    tags = ""
    if p["tags"]:
        tags = "".join('<span class="post-tag">%s</span>' % html.escape(t) for t in p["tags"])
    canonical = "%s/blog/%s.html" % (SITE, p["slug"])
    body = """
<main id="main">
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow"><a href="../blog.html">Writing</a></p>
      <h1>%(title)s</h1>
      <p class="post-meta">
        <time datetime="%(date)s">%(pretty)s</time>
        <span class="post-meta__dot">·</span>
        <span>%(minutes)d min read</span>
        %(tags)s
      </p>
    </div>
  </header>

  <section class="section" style="padding-top:2.25rem">
    <div class="wrap">
      <article class="post-body">%(body)s</article>
      <p class="post-back"><a href="../blog.html">← All writing</a></p>
    </div>
  </section>
</main>
""" % dict(title=html.escape(p["title"]), date=p["date"], pretty=pretty_date(p["date"]),
           minutes=p["minutes"], tags=tags, body=md_to_html(p["body"]))

    return render(head("%s — %s" % (p["title"], NAME),
                       p["summary"] or p["title"],
                       canonical, "writing", prefix="../")) + body + render(footer("../"))


def index_page(posts):
    if posts:
        cards = "\n".join("""
        <a class="post-card" href="blog/%s.html">
          <time class="post-card__date" datetime="%s">%s</time>
          <h2 class="post-card__title">%s</h2>
          <p class="post-card__summary">%s</p>
          <span class="post-card__meta">%d min read%s</span>
        </a>""" % (p["slug"], p["date"], pretty_date(p["date"]), html.escape(p["title"]),
                    html.escape(p["summary"]), p["minutes"],
                    (" · " + ", ".join(p["tags"])) if p["tags"] else "")
            for p in posts)
        listing = '<div class="posts">%s\n      </div>' % cards
    else:
        listing = '<p class="papers__empty">Nothing published yet.</p>'

    body = """
<main id="main">
  <header class="page-head">
    <div class="wrap">
      <p class="eyebrow">Writing</p>
      <h1>Notes and deep dives</h1>
      <p>Longer pieces on real-time vision, segmentation, and the things that come up while
         building and evaluating models.</p>
      <p class="post-feed"><a href="blog/feed.xml">Subscribe via RSS</a></p>
    </div>
  </header>

  <section class="section" style="padding-top:2.25rem">
    <div class="wrap">%s
    </div>
  </section>
</main>
""" % listing

    return render(head("Writing — %s" % NAME,
                       "Notes and deep dives on real-time computer vision, segmentation and medical imaging.",
                       SITE + "/blog.html", "writing")) + body + render(footer())


def feed(posts):
    items = "\n".join("""    <item>
      <title>%s</title>
      <link>%s/blog/%s.html</link>
      <guid>%s/blog/%s.html</guid>
      <pubDate>%s</pubDate>
      <description>%s</description>
    </item>""" % (html.escape(p["title"]), SITE, p["slug"], SITE, p["slug"],
                  _rfc822(p["date"]), html.escape(p["summary"]))
        for p in posts)
    return """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Writing — %s</title>
    <link>%s/blog.html</link>
    <description>Notes and deep dives on real-time computer vision.</description>
    <language>en</language>
%s
  </channel>
</rss>
""" % (NAME, SITE, items)


def _rfc822(iso):
    try:
        d = datetime.date.fromisoformat(iso)
        return d.strftime("%a, %d %b %Y 00:00:00 +0000")
    except Exception:
        return ""


def sitemap(posts):
    entries = [("%s/" % SITE, "2026-12-07", "1.0"),
               ("%s/publications.html" % SITE, "2026-12-07", "0.9"),
               ("%s/cv.html" % SITE, "2026-12-07", "0.8"),
               ("%s/blog.html" % SITE, "2026-12-07", "0.8")]
    for p in posts:
        entries.append(("%s/blog/%s.html" % (SITE, p["slug"]), p["date"] or "2026-12-07", "0.7"))
    urls = "\n".join("""  <url>
    <loc>%s</loc>
    <lastmod>%s</lastmod>
    <priority>%s</priority>
  </url>""" % e for e in entries)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % urls


# ---------------------------------------------------------------------- main --
def main():
    os.makedirs(BLOG_DIR, exist_ok=True)
    if not os.path.isdir(POSTS_DIR):
        os.makedirs(POSTS_DIR, exist_ok=True)

    posts = []
    for name in sorted(os.listdir(POSTS_DIR)):
        if name.endswith(".md"):
            p = parse_post(os.path.join(POSTS_DIR, name))
            if not p["draft"]:
                posts.append(p)
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)

    for p in posts:
        with open(os.path.join(BLOG_DIR, p["slug"] + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(post_page(p))
        print("post :", p["slug"])

    for target, content, label in [
            (os.path.join(ROOT, "blog.html"), index_page(posts), "blog.html"),
            (os.path.join(BLOG_DIR, "feed.xml"), feed(posts), "blog/feed.xml"),
            (os.path.join(ROOT, "sitemap.xml"), sitemap(posts), "sitemap.xml")]:
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        print("page :", label)

    # drop pages for posts that were deleted or unpublished
    keep = {p["slug"] + ".html" for p in posts}
    for name in os.listdir(BLOG_DIR):
        if name.endswith(".html") and name not in keep:
            os.remove(os.path.join(BLOG_DIR, name))
            print("remove:", name)

    print("\n%d post(s) published" % len(posts))


if __name__ == "__main__":
    main()
