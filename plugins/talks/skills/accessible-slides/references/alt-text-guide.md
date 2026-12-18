# Writing Alt Text for Figures

Alt text is the description a screen reader speaks in place of an image. For a
research talk, write it **like a figure caption in a paper**: say what the figure
shows, name the axes and units, and state the takeaway. Someone who can't see the
plot should still get its point.

## What to include

1. **What kind of figure** it is — "stacked bar chart", "ROC curve", "event
   display".
2. **Axes and units** — what's on x and y, and the scale if it matters (log, %).
3. **The takeaway** — the one thing the figure is there to show. This is the part
   people most often forget, and it's the most important.

Keep it to a sentence or two. You're conveying the message, not transcribing
every data point.

## Examples

**Poor:** `![chart](phlex-fte-chart.png)`
→ A screen reader says "chart" — useless.

**Better:** `![FTE by phase](phlex-fte-chart.png)`
→ Names it, but the listener still doesn't know what it says.

**Good:**
```markdown
![Stacked bar chart of FTE by project phase. X-axis: Phases 1-4 (2026-2028);
y-axis: full-time equivalents, 0-8. Effort peaks at ~7 FTE in Phase 3 before
dropping in Phase 4, with Module Porting the largest component throughout.](phlex-fte-chart.png)
```

**Logos** get short functional alt text: `![DUNE collaboration logo](dune-logo.svg)`
— enough to identify it; no need to describe the artwork. A logo that repeats on every
slide (in a footer or the template) is better marked decorative, so a screen
reader announces it once, on the title slide, and not on every slide.

## Syntax by tool

- **Marp / Remark.js / Markdown:** the text in the square brackets *is* the alt
  text: `![your description here](image.png)`. It is read by screen readers and
  does not appear on the slide, so be as descriptive as needed.
- **PowerPoint:** right-click the picture or chart → View Alt Text. Tick "Mark as
  decorative" for images that carry no information.
- **Google Slides:** right-click the image → Alt text.
- **Keynote:** select the image → Format → Image → Description.
- **Beamer / LaTeX:** `\includegraphics[alt={your description here}]{image}`, in
  recent LaTeX kernels.
- **Decorative images** that carry no information (a background flourish) can take
  empty alt — `![](bg.png)` — so screen readers skip them. Use this sparingly;
  almost every plot carries information.

## Quick test

Read your alt text aloud with your eyes closed. If you still understand what the
figure is telling the audience, it's good. If you'd be lost, add the takeaway.
