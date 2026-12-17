"""Okabe-Ito colorblind-safe palette + helpers for matplotlib and ROOT.

The Okabe-Ito palette (Okabe & Ito, 2008) is a set of 8 colors chosen to stay
distinguishable under the common types of colorblindness. From DUNE
"Accessibility in talks" (DocDB-31519).

Usage (matplotlib):
    from okabe_ito import OKABE_ITO, PALETTE, apply_mpl
    apply_mpl()                      # set the accessible prop_cycle globally
    plt.plot(x, y, color=OKABE_ITO["blue"])

Usage (ROOT):
    from okabe_ito import root_colors
    cols = root_colors()             # name -> TColor index, or {} if no ROOT
    h.SetLineColor(cols["vermillion"])

The companion `okabe-ito.mplstyle` does the same as apply_mpl() via
plt.style.use(), and also sets fonts/contrast — prefer it for full styling.
"""

from __future__ import annotations

# Canonical Okabe-Ito palette (name -> hex). Order matches the standard cycle;
# yellow is deprioritized because it has low contrast on a white canvas.
OKABE_ITO = {
    "black": "#000000",
    "orange": "#E69F00",
    "skyblue": "#56B4E9",
    "green": "#009E73",       # "bluish green"
    "yellow": "#F0E442",
    "blue": "#0072B2",
    "vermillion": "#D55E00",
    "purple": "#CC79A7",      # "reddish purple"
    "gray": "#999999",        # optional 9th, neutral
}

# Ordered list for cycling (8 core colors; gray is opt-in, excluded here).
PALETTE = [
    OKABE_ITO["black"],
    OKABE_ITO["orange"],
    OKABE_ITO["skyblue"],
    OKABE_ITO["green"],
    OKABE_ITO["yellow"],
    OKABE_ITO["blue"],
    OKABE_ITO["vermillion"],
    OKABE_ITO["purple"],
]

# Redundant-encoding cycles so series differ by shape as well as color — this is
# what makes plots read in grayscale.
LINESTYLES = ["-", "--", "-.", ":", "-", "--", "-.", ":"]
MARKERS = ["o", "s", "^", "D", "v", "P", "X", "*"]


def apply_mpl(with_markers: bool = True) -> None:
    """Set matplotlib's prop_cycle to the accessible color+linestyle(+marker) cycle.

    Pass with_markers=False for dense plots where per-point markers add clutter
    (you still get color + linestyle redundancy).
    """
    import matplotlib.pyplot as plt
    from cycler import cycler

    cyc = cycler(color=PALETTE) + cycler(linestyle=LINESTYLES)
    if with_markers:
        cyc = cyc + cycler(marker=MARKERS)
    plt.rcParams["axes.prop_cycle"] = cyc


def root_colors() -> dict:
    """Return {name: ROOT TColor index} for the palette, or {} if ROOT is absent.

    Guarded so this module imports fine in environments without PyROOT.
    """
    try:
        import ROOT  # type: ignore
    except Exception:
        return {}

    out = {}
    for name, hexcode in OKABE_ITO.items():
        out[name] = ROOT.TColor.GetColor(hexcode)
    return out


if __name__ == "__main__":
    # Quick self-check: print the palette and confirm matplotlib can apply it.
    for name, hexcode in OKABE_ITO.items():
        print(f"{name:12s} {hexcode}")
    try:
        apply_mpl()
        print("\nmatplotlib prop_cycle applied OK")
    except Exception as exc:  # pragma: no cover
        print(f"\nmatplotlib not available: {exc}")
