"""Local LabPlot defaults and conservative checks. No global style changes."""
from contextlib import contextmanager
from pathlib import Path
from itertools import combinations
from math import isfinite

import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.text import Text

PALETTE = ["#175E87", "#BE5022", "#147866", "#79569D", "#925821"]


@contextmanager
def paper(**overrides):
    available = {f.name for f in font_manager.fontManager.ttflist}
    families = [s for s in ("Arial", "SimSun", "宋体", "Noto Serif CJK SC",
                            "DejaVu Sans") if s in available]
    settings = {
        "font.family": families or ["sans-serif"], "font.size": 9,
        "axes.labelsize": 9, "axes.titlesize": 9, "legend.fontsize": 8,
        "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.frameon": True,
        "legend.loc": "upper right", "legend.facecolor": "white",
        "legend.handlelength": 1.0,
        "legend.edgecolor": "black", "legend.framealpha": 1, "legend.fancybox": False,
        "axes.spines.top": True, "axes.spines.right": True,
        "axes.spines.bottom": True, "axes.spines.left": True, "axes.edgecolor": "black",
        "xtick.top": False, "ytick.right": False, "xtick.bottom": True, "ytick.left": True,
        "xtick.labeltop": False, "ytick.labelright": False,
        "xtick.direction": "in", "ytick.direction": "in",
        "axes.linewidth": .85, "xtick.major.width": .75, "ytick.major.width": .75,
        "lines.linewidth": 1.1, "lines.markersize": 3.5,
        "axes.prop_cycle": mpl.cycler(color=PALETTE),
        "pdf.fonttype": 42, "svg.fonttype": "none", "savefig.bbox": None,
        "axes.grid": False, "figure.facecolor": "white", "axes.facecolor": "white"
    }
    with mpl.rc_context({**settings, **overrides}):
        yield


def grid_issues(rows, tol_mm=.5):
    """Compare the actual plot edges of a rectangular grid of Axes."""
    if len(rows) == 0 or len(rows[0]) == 0 or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Expected rectangular rows of axes")
    fig = rows[0][0].figure
    fig.canvas.draw()
    w, h = fig.get_size_inches() * 25.4
    issues = []
    for label, groups, edges, scale in (
        ("row", rows, ("y0", "y1"), h),
        ("column", zip(*rows), ("x0", "x1"), w),
    ):
        for i, group in enumerate(groups, 1):
            for edge in edges:
                numbers = [getattr(ax.get_position(), edge) * scale for ax in group]
                spread = max(numbers) - min(numbers)
                if spread > tol_mm:
                    issues.append(f"{label} {i}: {edge} spread {spread:.2f} mm")
    return issues


def label_issues(fig):
    """Screen for text overflow and collisions on the current raster canvas."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes, issues = [], []
    # Locators may create ticks outside the view. Their labels aren't rendered.
    outside = set()
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                if not lo <= tick.get_loc() <= hi:
                    outside.update((tick.label1, tick.label2))
    for text in fig.findobj(Text):
        if text in outside or not text.get_visible() or not text.get_text().strip():
            continue
        if text.axes is not None and not text.axes.get_visible():
            continue
        b = text.get_window_extent(renderer)
        if b.width <= 0 or b.height <= 0 or not all(map(isfinite, b.extents)):
            continue
        if not b.overlaps(fig.bbox):
            if text.axes is not None or text in fig.texts:
                issues.append(f"Outside canvas? {text.get_text()[:48]}")
            continue
        label = text.get_text()[:48]
        if min(b.x0, b.y0, fig.bbox.x1-b.x1, fig.bbox.y1-b.y1) < -1:
            issues.append(f"Clipped? {label}")
        boxes.append((label, b))
    for (a, x), (b, y) in combinations(boxes, 2):
        if min(x.x1,y.x1)-max(x.x0,y.x0)>1 and min(x.y1,y.y1)-max(x.y0,y.y0)>1:
            issues.append(f"Overlap? {a} / {b}")
    return issues


def export(fig, stem, dpi=600):
    """Write the full canvas at the specified print size. Call inside paper()."""
    base = Path(stem)
    base.parent.mkdir(parents=True, exist_ok=True)
    issues = label_issues(fig)
    for ext in (".pdf", ".png"):
        fig.savefig(base.parent / (base.name + ext), dpi=dpi, bbox_inches=None)
    return issues
