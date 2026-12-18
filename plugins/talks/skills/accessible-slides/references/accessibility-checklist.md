# Slide Accessibility Checklist

Full guidance behind the `accessible-slides` skill, crediting **Asa Nehm (DUNE)**
and DUNE's "Accessibility in talks" (DocDB-31519). Use this when auditing a deck
or when you need a specific value. Each pillar opens with *why* the fix matters,
because understanding the reason helps you adapt it to cases this list doesn't
name.

## 1. Colorblindness

**Why.** About **8% of men and 0.5% of women** are colorblind, predominantly
red-green. A figure that separates lines or bars by color alone is unreadable
for them — and for anyone viewing a grayscale printout or a projector with poor
color.

- **Don't rely on red vs. green.** The quick fix is to swap green for **blue** —
  blue stays distinct under the common deficiencies.
- **Make plots read in black and white.** If it survives grayscale, it survives
  colorblindness. Distinguish series by **line style and marker**, not just hue.
- **Use the Okabe-Ito palette** (below) — it is designed for the most common
  colorblindness types.
- **Bars/areas:** add **hatching** or direct labels; color is not enough.

### Okabe-Ito palette

| Name | Hex | RGB |
|---|---|---|
| Black | `#000000` | 0, 0, 0 |
| Orange | `#E69F00` | 230, 159, 0 |
| Sky Blue | `#56B4E9` | 86, 180, 233 |
| Bluish Green | `#009E73` | 0, 158, 115 |
| Yellow | `#F0E442` | 240, 228, 66 |
| Blue | `#0072B2` | 0, 114, 178 |
| Vermillion | `#D55E00` | 213, 94, 0 |
| Reddish Purple | `#CC79A7` | 204, 121, 167 |

A neutral gray `#999999` is sometimes added for a 9th category. Ready-to-use in
`../assets/okabe_ito.py` (matplotlib + ROOT) and `../assets/okabe-ito.mplstyle`.

References: Okabe-Ito explainer (siegal.bio.nyu.edu/color-palette/);
`github.com/DUNE/dune_plot_style` for the official ROOT/matplotlib implementation.

## 2. Low vision / blindness

**Why.** Audience members may use a **screen reader** to follow along. Screen
readers need text they can parse — alt text for images, slide titles, and a
version of the deck that keeps them — and they can't read a flat PDF of a slide
image well.

- **Upload in advance, in two formats:** the **PDF** (opens universally) **and**
  a version a screen reader can read: the `.pptx`, a tagged PDF, a Google
  Slides link, or an HTML export (Marp, Remark.js). Speaker notes that
  summarize each slide help too.
- **A title on every slide.** Screen-reader users move through a deck by
  slide titles.
- **Alt text on every figure and logo.** Briefly say what the plot shows, what
  the axes are, units, and the takeaway — like a paper caption. See
  `alt-text-guide.md`.
  A logo that repeats on every slide can be marked decorative instead, so a
  screen reader doesn't announce it 30 times.
- **For math**, sharing a text source (e.g. the LaTeX/Markdown) helps screen
  readers parse formulas.
- **High contrast**, but avoid pure-black-on-pure-white glare. Use:
  - Off-black text: **`#424242`** (or lighter **`#737373`**)
  - Off-white background: **`#fafafa`**

## 3. Dyslexia

**Why.** People with dyslexia often describe letters as seen "in 3D but rotated,"
making `b`/`d` and `q`/`p` hard to tell apart. Dense text, decorative fonts, and
high-glare backgrounds make this worse; **visual stress** is a commonly
associated condition, which is why a pure-white background can be physically
uncomfortable.

- **No text walls.** Short bullets, one idea each. Splitting colors across the
  text does **not** help — it hurts.
- **Sans-serif font.** Names usually start with "Sans"; Arial is sans-serif.
  Serifs add visual noise that's harder to decode.
- **Emphasize with bold.** Avoid underlines (they crowd letters). Bold is best;
  a highlight or a different color is a weaker fallback (and color hurts
  colorblind viewers); italics only if necessary.
- **Off-white / pastel background** to cut glare — e.g. light green or peach.
  In Marp, the accessible theme uses `#fafafa` by default and offers a `pastel`
  slide class; in other tools, set the background in the theme.

## Audit checklist

Walk these when reviewing a deck. Report findings located to a specific slide.

- [ ] Theme uses off-white background + off-black text (not pure white/black).
- [ ] Font is sans-serif throughout.
- [ ] No slide is a wall of text; bullets are short, one idea each.
- [ ] Emphasis uses **bold**, not underline or color-only.
- [ ] Every figure/plot has descriptive, caption-style alt text.
- [ ] Every logo has alt text, or is marked decorative if it repeats on every slide.
- [ ] Plot series are distinguishable in **grayscale** (line style / marker / hatch).
- [ ] Plot colors come from Okabe-Ito; no red-vs-green-only encoding.
- [ ] Every slide has a title.
- [ ] Plan to upload **the PDF plus a screen-reader version** (`.pptx`, tagged PDF, Slides link or HTML).
