---
name: accessible-slides
description: >-
  Make slide decks and their plots accessible for colorblindness, low vision,
  and dyslexia, whatever the tool: PowerPoint, Keynote, Google Slides, Beamer,
  Marp or Remark.js. Use when creating or reviewing a talk or its figures, or
  when the user mentions accessible slides,
  colorblind-safe or colorblind-friendly plots, Okabe-Ito colors, alt text for
  figures, high-contrast or dyslexia-friendly slides, B&W-readable plots, or
  preparing a talk for Indico. Trigger whenever a deck (.pptx, .key, PDF,
  Beamer .tex, Markdown) or its figures are being built, styled, or reviewed,
  even if the word "accessibility" is never said.
---

# Accessible Slides

Make slide decks and the plots in them usable by the widest possible audience.
The rules are the same in every tool; only the way you apply them changes (see
**Apply it in your tool**). Credit to **Asa Nehm (DUNE)** for the accessibility
guidance that informed this skill, drawn from DUNE's "Accessibility in talks"
(DocDB-31519). It targets three groups whose needs are easy to meet once you
know the moves.

**Why it matters.** Roughly **8% of men and 0.5% of women** are colorblind
(mostly red-green), so a plot that distinguishes series by color alone is
unreadable for many in any audience. People with low vision rely on **screen
readers**, which need alt text and an HTML version of the deck. People with
**dyslexia** struggle with walls of text, serif fonts, and high-glare white
backgrounds. None of these fixes hurt anyone else — they make slides clearer
for everyone.

This skill works in two modes:
- **Generate** — build a new deck or plot that is accessible from the start.
- **Audit** — review an existing deck/plot and report concrete fixes.

## The three pillars (quick reference)

| Pillar | Do this | Avoid |
|---|---|---|
| **Colorblindness** | Okabe-Ito palette; distinguish series by **line style + marker**, not color alone; check it reads in B&W | Red-vs-green; color as the only signal |
| **Low vision / blindness** | Alt text on every figure; slide titles; upload the PDF **plus** a version a screen reader can read; off-black on off-white | Tiny text; color-only emphasis; no alt text |
| **Dyslexia** | Sans-serif; short bullets, one idea each; **bold** for emphasis; off-white/pastel background | Text walls; serif fonts; underline; pure-white glare |

The full checklist with every hex code and the rationale lives in
`references/accessibility-checklist.md` — read it when auditing, or when you need
a value you don't remember.

## The Okabe-Ito palette

Eight colors chosen to stay distinguishable under the common colorblindness
types. Use these for plot series, accent text, and deck highlights.

| Name | Hex |
|---|---|
| Black | `#000000` |
| Orange | `#E69F00` |
| Sky Blue | `#56B4E9` |
| Bluish Green | `#009E73` |
| Yellow | `#F0E442` |
| Blue | `#0072B2` |
| Vermillion | `#D55E00` |
| Reddish Purple | `#CC79A7` |

The machine-readable palette and helpers for matplotlib and ROOT are in
`assets/okabe_ito.py`.

## Generating an accessible deck

These steps hold in any tool. **Apply it in your tool**, below, says where each
setting lives.

1. **Set the colors and font once, in the theme.** Off-white background
   (`#fafafa`), off-black text (`#424242`), a sans-serif font, and the
   Okabe-Ito colors as the theme's accent colors. Setting them in the theme,
   not slide by slide, keeps every slide consistent.

2. **Keep slides light.** One idea per bullet, short lines, no paragraphs of
   prose. If a slide is filling up, split it. This is the single biggest help
   for dyslexic readers and it sharpens the talk for everyone.

3. **Emphasize with bold.** Never underline for emphasis and don't lean on color
   alone — bold survives colorblindness and reads cleanly. Italics only if you
   must.

4. **Color the Okabe-Ito way.** If you do use color for meaning, pull from the
   palette above and pair it with a second cue (an icon, bold, a label) so the
   meaning survives in grayscale.

5. **Give every slide a title and every figure alt text.** Screen-reader users
   move through a deck by slide titles, and hear a figure only through its alt
   text. Write real, caption-style alt text, not "plot.png"; see **Styling
   plots** and `references/alt-text-guide.md`. Mark purely decorative images
   (logos repeated on every slide, background shapes) as decorative where the
   tool allows it.

6. **Upload the PDF plus a version a screen reader can read.** The PDF opens
   everywhere, so upload it to Indico as usual. Next to it, upload or link a
   version that keeps the text and alt text: the `.pptx`, a tagged PDF, the
   Google Slides link, or an HTML export, depending on the tool.

## Apply it in your tool

| Tool | Colors and font | Alt text and titles | Version for screen readers |
|---|---|---|---|
| **PowerPoint** | Design → Variants → Colors → Customize Colors: Okabe-Ito as Accent 1–6, `#fafafa`/`#424242` as Light 1/Dark 1. Fonts in the same menu. | Right-click a picture → View Alt Text, or tick "Mark as decorative". Use layouts with a title placeholder. | Upload the `.pptx`. When saving as PDF, tick Options → "Document structure tags for accessibility". Run Review → Check Accessibility before uploading. |
| **Google Slides** | Slide → Edit theme: set the theme colors and fonts. | Right-click an image → Alt text. | Share a view link to the Slides, or download a `.pptx`. |
| **Keynote** | Edit the theme's colors and text styles in a master slide. | Select an image → Format → Image → Description. | Export a PDF; the descriptions go with it. Also share the `.pptx` export if people use Windows. |
| **Beamer** | `\definecolor{okabeorange}{HTML}{E69F00}` and friends, then `\setbeamercolor`. Beamer's default font is already sans-serif. | `\includegraphics[alt={...}]{file}` in recent LaTeX kernels. Every frame gets a `\frametitle`. | Tagged PDF from LaTeX is still experimental and Beamer support is patchy. Upload the PDF plus the `.tex` source or a notes version. |
| **Marp** | `assets/marp-accessible.css` sets all of this; use `theme: accessible` in the front matter. | `![alt text](figure.png)` and a heading on every slide. | `marp --pdf` and `marp --html`; share the HTML link next to the PDF. |
| **Remark.js** | Copy the color and font rules from `assets/marp-accessible.css` into the deck's CSS. | `![alt text](figure.png)` and a heading on every slide. | The deck is already HTML: share its link next to the PDF from DeckTape. |

For Marp, the front matter looks like this:

```yaml
---
marp: true
theme: accessible
---
```

## Styling plots so they read for everyone

A plot is accessible when a colorblind viewer *and* a black-and-white printout
both convey the same information. The trick is **redundant encoding**: never let
color be the only difference between two series.

- **Use the bundled style.** Load `assets/okabe-ito.mplstyle`, which cycles the
  Okabe-Ito colors **together with line styles and markers** so every series is
  distinct by shape as well as hue:
  ```python
  import matplotlib.pyplot as plt
  plt.style.use("/path/to/assets/okabe-ito.mplstyle")
  ```
  Or import the palette directly: `from okabe_ito import OKABE_ITO, apply_mpl`.

- **For bar/area charts**, color isn't enough on its own — add **hatching**
  (`hatch='//'`, `'..'`, `'xx'`, …) or direct labels so each category is
  identifiable in grayscale. Stacked bars whose segments differ only by color are
  the most common failure.

- **Check it in B&W.** Convert the figure to grayscale (or just imagine it
  printed) and confirm you can still tell the series apart. If you can't, add a
  marker, dash pattern, or hatch.

- **DUNE plot style.** `github.com/DUNE/dune_plot_style` is the upstream
  reference and ships Okabe-Ito for ROOT and matplotlib; the bundled assets here
  let you get the same result without that install. Mention it if the user wants
  the official package.

## Auditing an existing deck

When asked to review a deck or plot before a talk, work from whatever the user
has. A PDF export works for any tool; read it page by page.

1. Read `references/accessibility-checklist.md` and walk it pillar by pillar.
2. For a `.pptx`, run `scripts/check_pptx_alt_text.py talk.pptx` (or
   `uv run scripts/check_pptx_alt_text.py talk.pptx`, which installs
   python-pptx for you). It lists every picture and chart with missing,
   placeholder or auto-generated alt text, and every slide without a title.
   A PDF can't show alt text, so this is the one check that needs the source.
3. Report **concrete, located findings** — name the slide and the fix
   ("Slide 4: the figure has no alt text" / "the orange-vs-green legend fails in
   grayscale; switch green to Okabe-Ito Sky Blue and add markers").
4. Always check the easy-to-miss items: alt text present and descriptive,
   slide titles, contrast (off-black on off-white, not low-contrast
   gray-on-white), sans-serif font, no text-wall slides, and whether a version
   a screen reader can read will be uploaded next to the PDF.

## Bundled resources

- `assets/marp-accessible.css` — drop-in accessible Marp theme; its color and font rules also work in Remark.js CSS.
- `assets/okabe-ito.mplstyle` — matplotlib style cycling color + line style + marker.
- `assets/okabe_ito.py` — palette constants and matplotlib/ROOT helpers.
- `scripts/check_pptx_alt_text.py` — lists pictures and charts without useful alt text, and slides without titles, in a `.pptx`.
- `references/accessibility-checklist.md` — full DocDB-31519 guidance + audit checklist.
- `references/alt-text-guide.md` — how to write figure alt text the caption way.
