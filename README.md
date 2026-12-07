# mohamedac29.github.io

Personal academic site for **Mohammed A. M. Elhassan** — postdoctoral fellow,
Zhejiang Normal University.

Plain HTML and CSS. No build step, no Jekyll, no dependencies. Upload the files and
GitHub Pages serves them as they are.

```
index.html          home: research statement, about, research areas, selected papers,
                    news feed, open-source models, contact
publications.html   all 20 papers: year filter, full author lists, expandable abstracts,
                    DOI / code / BibTeX links
cv.html             education, appointments, publications, software, skills
404.html            not-found page
css/style.css       all styling (light + dark mode + print)
js/main.js          mobile menu, year filter, abstract toggles, copy-BibTeX, news expander
assets/             favicon, social card, cv.pdf, portrait
assets/figures/     one teaser figure per paper (csnet, p2at, sfgnet, tspfusion)
sitemap.xml         keep in sync if you add pages
robots.txt
.nojekyll           tells GitHub Pages to serve files as-is
```

---

## Before you publish: three things to fill in

1. **Email** — the site uses the placeholder `mohammed.elhassan@example.com`.
   Search and replace it across `index.html`, `publications.html`, `cv.html`,
   `404.html` (and the JSON-LD block in each `<head>`).

2. **Portrait** — `assets/profile.jpg` (640 × 800) is already in place, cropped from
   `assets/Mohammed.png`. The backdrop was recoloured from bright red to a deep burgundy
   so it sits with the site palette; the untouched original is still in `assets/`, so
   swap it back in if you prefer the red. Missing file = monogram fallback, never broken.

3. **CV dates** — `cv.html` shows `Current` for the postdoc and no date for the Ph.D.
   Add the years the way `2015` and `2012` are written
   (`<div class="entry__when">2021–2025</div>`).

`assets/cv.pdf` was generated from `cv.html` by printing the page. Regenerate it with:

```bash
chrome --headless --no-pdf-header-footer --print-to-pdf=assets/cv.pdf http://localhost:8000/cv.html
```

---

## Publishing

Your repository still holds the Academic Pages Jekyll template. Replace it:

1. Delete the template's files from the repository root:
   `_config.yml`, `Gemfile`, `Gemfile.lock`, `package.json`, `README.md`, `LICENSE`,
   `CONTRIBUTING.md`, `talkmap.py`, `talkmap.ipynb`, `index.md`, `index.html`,
   `assets/`, `images/`, `files/`, `markdown_generator/`, `talkmap/`,
   `_data/`, `_drafts/`, `_includes/`, `_layouts/`, `_pages/`, `_portfolio/`,
   `_posts/`, `_publications/`, `_sass/`, `_talks/`, `_teaching/`, `.github/`.
2. Upload everything from this folder to the repository root
   (`git add . && git commit -m "Rebuild site" && git push`, or drag-and-drop on github.com).
3. Commit. Pages redeploys in about a minute at https://mohamedac29.github.io/.

## Preview locally
 
```bash
python -m http.server 8000
# then open http://localhost:8000
```

---

## Editing

- **Add a paper figure**: drop a JPEG/PNG in `assets/figures/`, then add
  `fig="assets/figures/name.jpg"` and `figalt="what the figure shows"` to that paper's
  `P(...)` entry in `_build/build.py` and rebuild — or paste this inside
  `<div class="pub__body">` in the generated HTML:
  `<a class="pub__figure" href="..." target="_blank"><img src="..." alt="..."></a>`
  and add the `pub__body--fig` class to the wrapper. Four papers have figures today
  (CSNet, P2AT, SFGNet, TSPFusion); the rest simply render without a thumbnail.
- **Add a paper**: copy an `<article class="pub" data-pub-year="2026">` block in
  `publications.html` (and in `index.html` if it belongs under *Selected*). Update the
  title, authors, venue, month/year and DOI. Add
  `<button class="chip-link" type="button" data-toggle="abs-20" aria-expanded="false"
  aria-controls="abs-20"><span>Abstract</span></button>` plus a matching
  `<div class="pub__abstract" id="abs-20" hidden>` to give it an expandable abstract.
  The `data-bib` attribute holds the BibTeX that the copy button writes to the
  clipboard — keep it on one line, with `\n` where line breaks belong.
- **The year filter** reads `data-pub-year` and the chips in `.filters`, so a new year
  needs a matching `<button class="filter" data-filter="YYYY" aria-pressed="false">`.
- **Add a news item**: copy a `<div class="news__item">` block in `index.html`.
  Items after the first six start hidden behind *Show older updates*
  (`NEWS_VISIBLE` in the build script, or the `is-hidden` class on the element).
- **Change colours or type**: everything lives in the `:root` block at the top of
  `css/style.css` — `--accent`, `--serif`, `--sans` and the neutral ramp. Dark mode is
  a second `:root` inside `@media (prefers-color-scheme: dark)`.
- **Print / PDF CV**: open `cv.html` and print to PDF — navigation, colour blocks,
  the CV sidebar and the download buttons are dropped, the rest is set in 10.5 pt type.

### Where the abstracts come from

Each paper's abstract and full author list were pulled from OpenAlex
(`_build/abstracts.json`). Six papers — mostly Elsevier titles such as *Expert Systems
with Applications* and *Engineering Applications of Artificial Intelligence* — do not
expose abstracts, so those rows show links only. That is why the page says "where
available". If you have the missing abstracts, paste them into the corresponding
`<div class="pub__abstract">` block.

The generators in `_build/` (`build.py`, `gen_images.py`, `fetch_abstracts.py`)
produced these pages from the ORCID record. They are development helpers, not part of
the site — you can ignore or delete them.
