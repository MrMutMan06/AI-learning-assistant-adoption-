"""Shared chart style for Group 1's Matplotlib charts.

How to use it in any notebook inside notebooks/:

    from chart_style import apply_style, COLOURS, CONTEXT_GREY, save_chart

    apply_style()                      # call once, before making any figure
    fig, ax = plt.subplots()
    ax.plot(x, y, color=COLOURS[0])    # take colours in order: COLOURS[0], COLOURS[1], ...
    save_chart(fig, "rq1_tasks_over_time")   # -> visuals/rq1_tasks_over_time.png

Why a shared style? So the five charts look like they come from one report:
same fonts, same colours in the same order, same quiet gridlines, same export size.
"""

from pathlib import Path

import matplotlib.pyplot as plt

## Colours, always taken in this order (series 1 = blue, series 2 = orange, ...).
## The order was checked to stay distinguishable for colour-blind readers.
## Never reuse a colour for a different meaning within one chart.
COLOURS = [
    "#257de0",  # 1 blue
    "#f47230",  # 2 orange
    "#00b894",  # 3 aqua
    "#f2a600",  # 4 yellow
    "#ee7fac",  # 5 magenta
    "#008a17",  # 6 green
    "#6a4ce2",  # 7 violet
    "#ec4647",  # 8 red
]

## For "context" data that sits behind the highlighted series
CONTEXT_GREY = "#c2c2c2"

## Text and chrome
TEXT = "#191919"         # titles, labels, values
TEXT_SECONDARY = "#666666"  # axis ticks, axis titles, legend, captions
GRID = "#e7e7e7"         # gridlines
AXIS = "#c2c2c2"         # axis lines

## Where exported charts go: <repo>/visuals/
VISUALS_DIR = Path(__file__).resolve().parent.parent / "visuals"


def apply_style():
    """Set the group's Matplotlib defaults. Call once at the top of a notebook."""
    plt.rcParams.update({
        ## Figure and export
        "figure.figsize": (9, 5.5),
        "figure.dpi": 100,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "figure.facecolor": "white",
        "axes.facecolor": "white",

        ## Text
        "font.family": "sans-serif",
        "font.size": 11,
        "text.color": TEXT,
        "axes.titlesize": 14,
        "axes.titleweight": "semibold",
        "axes.titlelocation": "left",
        "axes.titlepad": 14,
        "axes.labelsize": 11,
        "axes.labelcolor": TEXT_SECONDARY,
        "xtick.color": TEXT_SECONDARY,
        "ytick.color": TEXT_SECONDARY,

        ## Axes: no box, only the bottom and left lines, in a light grey
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": AXIS,
        "axes.linewidth": 1,

        ## Gridlines: horizontal only, thin, solid, behind the data
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": GRID,
        "grid.linewidth": 1,
        "grid.linestyle": "-",
        "axes.axisbelow": True,

        ## Lines and markers
        "lines.linewidth": 2,
        "lines.solid_capstyle": "round",
        "lines.solid_joinstyle": "round",
        "lines.markersize": 8,

        ## Colours in the group's order
        "axes.prop_cycle": plt.cycler(color=COLOURS),

        ## Legend: no frame
        "legend.frameon": False,
        "legend.fontsize": 10,
        "legend.labelcolor": TEXT_SECONDARY,
    })


def save_chart(fig, name):
    """Save a figure as visuals/<name>.png and return the path."""
    VISUALS_DIR.mkdir(exist_ok=True)
    path = VISUALS_DIR / f"{name}.png"
    fig.savefig(path)
    print(f"Saved {path.relative_to(VISUALS_DIR.parent)}")
    return path
