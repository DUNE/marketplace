---
name: accessible-slides
description: >-
  Make Marp and Remark.js slide decks and their plots accessible for
  colorblindness, low vision, and dyslexia. Use when creating or reviewing
  Markdown slide decks, or when the user mentions accessible slides,
  colorblind-safe or colorblind-friendly plots, Okabe-Ito colors, alt text for
  figures, high-contrast or dyslexia-friendly slides, B&W-readable plots, or
  preparing a talk for Indico. Trigger whenever a Markdown deck or its figures
  are being built, styled, or reviewed, even if the word "accessibility" is
  never said.
---

# Accessible Slides

Make Markdown slide decks (Marp, Remark.js) and the plots in them usable by the
widest possible audience. Credit to **Asa Nehm (DUNE)** for the accessibility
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
| **Low vision / blindness** | Alt text on every figure; export **PDF *and* HTML**; off-black on off-white | Tiny text; color-only emphasis; no alt text |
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

1. **Use the accessible theme.** Apply `assets/marp-accessible.css` as the Marp
   theme. It already
   sets the off-white `#fafafa` background, off-black `#424242` text, a
   sans-serif font stack, **bold** (not underline) emphasis, and Okabe-Ito accent
   classes. Reference it in frontmatter:
   ```yaml
   ---
   marp: true
   theme: accessible
   ---
   ```
   For Remark.js, fold the same color/font rules into the deck's CSS.

2. **Keep slides light.** One idea per bullet, short lines, no paragraphs of
   prose. If a slide is filling up, split it. This is the single biggest help
   for dyslexic readers and it sharpens the talk for everyone.

3. **Emphasize with bold.** Never underline for emphasis and don't lean on color
   alone — bold survives colorblindness and reads cleanly. Italics only if you
   must.

4. **Color the Okabe-Ito way.** If you do use color for meaning, pull from the
   palette above and pair it with a second cue (an icon, bold, a label) so the
   meaning survives in grayscale.

5. **Alt text on every figure.** Each `![alt](image.png)` needs a real,
   caption-style description — not "plot.png". See **Styling plots** and
   `references/alt-text-guide.md`.

6. **Export both formats and share the HTML.** Export the deck to **PDF and
   HTML** (`marp --pdf` and `marp --html`), upload the PDF to Indico, and
   share the HTML link alongside it. Screen readers parse HTML far better than
   PDF, and PDF opens everywhere — together they cover the room.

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

When asked to review a deck/plot before a talk:

1. Read `references/accessibility-checklist.md` and walk it pillar by pillar.
2. Report **concrete, located findings** — name the slide and the fix
   ("Slide 4: the figure has no alt text" / "the orange-vs-green legend fails in
   grayscale; switch green to Okabe-Ito Sky Blue and add markers").
3. Always check the easy-to-miss items: alt text present and descriptive,
   contrast (off-black on off-white, not low-contrast gray-on-white), sans-serif
   font, no text-wall slides, and whether a **PDF + HTML** pair will be uploaded.

## Bundled resources

- `assets/marp-accessible.css` — drop-in accessible Marp theme.
- `assets/okabe-ito.mplstyle` — matplotlib style cycling color + line style + marker.
- `assets/okabe_ito.py` — palette constants and matplotlib/ROOT helpers.
- `references/accessibility-checklist.md` — full DocDB-31519 guidance + audit checklist.
- `references/alt-text-guide.md` — how to write figure alt text the caption way.
