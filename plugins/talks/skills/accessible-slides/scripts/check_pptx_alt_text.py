#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["python-pptx>=0.6.21"]
# ///
"""List pictures and charts in a PowerPoint deck that lack useful alt text.

Also lists slides without a title, because screen-reader users move through a
deck by slide titles. Shapes marked "Decorative" in PowerPoint are skipped.

Usage:
    uv run check_pptx_alt_text.py talk.pptx
    python3 check_pptx_alt_text.py talk.pptx   # needs python-pptx installed

Exit status: 0 if nothing was found, 1 if there are findings, 2 on bad input.
"""

import argparse
import re
import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    from pptx.oxml.ns import qn
except ImportError:
    sys.exit("python-pptx is not installed. Run with `uv run`, or `pip install python-pptx`.")

# Alt text that is really a file name or PowerPoint's default shape name.
PLACEHOLDER = re.compile(
    r"^\s*$"
    r"|\.(png|jpe?g|gif|svg|pdf|eps|emf|wmf|tiff?|bmp)\s*$"
    r"|^(picture|image|graphic|chart|figure|plot|screenshot|photo|img)\s*\d*\s*$",
    re.IGNORECASE,
)
# PowerPoint also inserts auto-generated text such as
# "A picture containing text  Description automatically generated".
AUTO_GENERATED = re.compile(r"description automatically generated", re.IGNORECASE)


def c_nv_pr(shape):
    """Return the shape's cNvPr element, which holds name, descr and title."""
    return shape._element.find(".//" + qn("p:cNvPr"))


def is_decorative(props):
    """True if the shape is marked Decorative (an a16/adec extension)."""
    return props is not None and b"decorative" in _xml(props) and b'val="1"' in _xml(props)


def _xml(element):
    from lxml import etree

    return etree.tostring(element)


def walk(shapes):
    """Yield every shape, descending into groups."""
    for shape in shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(shape.shapes)
        else:
            yield shape


def needs_alt_text(shape):
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        return "picture"
    if getattr(shape, "has_chart", False) and shape.has_chart:
        return "chart"
    # A picture placeholder that has been filled with an image.
    if shape.is_placeholder and shape._element.find(".//" + qn("p:blipFill")) is not None:
        return "picture"
    return None


def check(path):
    findings = []
    deck = Presentation(path)
    for number, slide in enumerate(deck.slides, start=1):
        title = slide.shapes.title
        if title is None or not title.has_text_frame or not title.text_frame.text.strip():
            findings.append((number, "slide", "no slide title (screen readers navigate by title)"))
        for shape in walk(slide.shapes):
            kind = needs_alt_text(shape)
            if kind is None:
                continue
            props = c_nv_pr(shape)
            if is_decorative(props):
                continue
            descr = (props.get("descr") if props is not None else "") or ""
            label = f'{kind} "{shape.name}"'
            if PLACEHOLDER.search(descr):
                problem = "no alt text" if not descr.strip() else f'alt text is a placeholder: "{descr.strip()}"'
                findings.append((number, label, problem))
            elif AUTO_GENERATED.search(descr):
                findings.append((number, label, "alt text was generated automatically; check and rewrite it"))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("deck", type=Path, help="a .pptx file")
    args = parser.parse_args()
    if not args.deck.is_file() or args.deck.suffix.lower() != ".pptx":
        print(f"not a .pptx file: {args.deck}", file=sys.stderr)
        return 2
    findings = check(args.deck)
    for number, what, problem in findings:
        print(f"Slide {number}: {what}: {problem}")
    print(f"{len(findings)} finding(s) in {args.deck.name}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
