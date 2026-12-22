"""Charts for brooder_allocation.ipynb."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch, Rectangle

BLUE, ORANGE = "#257de0", "#f47230"
GRAY, LIGHT_GRAY, GRID = "#a8a8a8", "#e7e7e7", "#e7e7e7"
INK, MUTED = "#191919", "#666666"
BLUES = LinearSegmentedColormap.from_list(
    "blues", ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]
)

plt.rcParams.update(
    {
        "figure.dpi": 130,
        "font.size": 10,
        "text.color": INK,
        "axes.edgecolor": "#c2c2c2",
        "axes.labelcolor": MUTED,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
    }
)


def _title(ax, text):
    ax.set_title(text, loc="left", fontsize=12, fontweight="bold", pad=12)


def rotation(brooder=(35, 25), finisher=(105, 15), flocks=6, last_day=360):
    """How one brooder alternates between two groups of finishers."""
    fig, ax = plt.subplots(figsize=(10, 2.7))
    rows = {"Brooder": 2, "Group A": 1, "Group B": 0}

    def bar(row, start, days, color, label=""):
        days = min(days, last_day - start)
        if days <= 0:
            return
        ax.barh(rows[row], days, left=start, height=0.62, color=color, edgecolor="white", linewidth=2)
        if label and days >= 25:
            ax.text(start + days / 2, rows[row], label, ha="center", va="center", color="white", fontsize=9)

    for n in range(flocks):
        group, color = [("Group A", BLUE), ("Group B", ORANGE)][n % 2]
        start = n * sum(brooder)
        moved = start + brooder[0]
        bar("Brooder", start, brooder[0], color, f"Flock {n + 1}")
        bar("Brooder", moved, brooder[1], LIGHT_GRAY)
        bar(group, moved, finisher[0], color, f"Flock {n + 1}")
        bar(group, moved + finisher[0], finisher[1], LIGHT_GRAY)

    ax.set_yticks(list(rows.values()), list(rows))
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.set_xticks(range(0, last_day + 1, 60))
    ax.set_xlim(0, last_day)
    ax.set_xlabel("Day")
    ax.spines["left"].set_visible(False)
    ax.legend(
        handles=[Patch(color=LIGHT_GRAY, label="Cleaning")],
        loc="lower right", bbox_to_anchor=(1, 1), frameon=False, labelcolor=MUTED,
    )
    _title(ax, "Each group is ready again just as its next flock arrives")


def annual_distance(km, highlight):
    """Bars comparing yearly distance. km is a Series, in the order to show."""
    fig, ax = plt.subplots(figsize=(10, 3.3))
    y = np.arange(len(km))[::-1]
    ax.barh(y, km, height=0.62, color=[BLUE if name == highlight else GRAY for name in km.index])
    for pos, (name, value) in zip(y, km.items()):
        ax.text(
            value + 4000, pos, f"{value:,.0f} km", va="center", fontsize=9.5,
            fontweight="bold" if name == highlight else "normal",
        )
    ax.set_yticks(y, km.index)
    ax.tick_params(axis="y", length=0, labelcolor=INK)
    ax.set_xlim(0, km.max() * 1.14)
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)
    _title(ax, "The plan cuts driving by more than half")


def assignments(distance, plan):
    """Distance from every brooder to every finisher, with the chosen pairs outlined."""
    order = sorted(plan.index, key=lambda j: (plan.brooder[j], distance.at[j, plan.brooder[j]]))
    grid = distance.loc[order].T
    fig, ax = plt.subplots(figsize=(13, 3.7))
    image = ax.imshow(grid, cmap=BLUES, aspect="auto", vmin=0)
    for x, j in enumerate(order):
        row = grid.index.get_loc(plan.brooder[j])
        ax.add_patch(Rectangle((x - 0.5, row - 0.5), 1, 1, fill=False, edgecolor=ORANGE, linewidth=2, clip_on=False))
    ax.set_xticks(range(len(order)), order, rotation=90, fontsize=7.5)
    ax.set_yticks(range(len(grid)), grid.index)
    ax.tick_params(length=0)
    ax.set_xlabel("Finisher")
    ax.set_ylabel("Brooder")
    for spine in ax.spines.values():
        spine.set_visible(False)
    bar = fig.colorbar(image, ax=ax, pad=0.01, aspect=16)
    bar.outline.set_visible(False)
    bar.set_label("One-way distance (km)")
    ax.legend(
        handles=[Patch(fill=False, edgecolor=ORANGE, linewidth=2, label="Assigned")],
        loc="lower right", bbox_to_anchor=(1, 1), frameon=False, labelcolor=MUTED,
    )
    _title(ax, "Most finishers get their birds from a nearby brooder")


def trip_lengths(trips):
    """Trips per year by distance, before and after, above the death rate per trip."""
    fig, (top, bottom) = plt.subplots(
        2, 1, figsize=(11, 5.6), sharex=True, gridspec_kw={"height_ratios": [2, 1], "hspace": 0.42}
    )
    x = np.arange(len(trips))
    top.bar(x - 0.21, trips["Company records"], 0.38, color=GRAY, label="Company records")
    top.bar(x + 0.21, trips["Recommended plan"], 0.38, color=BLUE, label="Recommended plan")
    top.legend(facecolor="white", edgecolor="white", framealpha=1, labelcolor=INK)
    top.yaxis.set_major_formatter(lambda value, _: f"{value:,.0f}")
    top.grid(axis="y")
    _title(top, "Trips per year: long hauls mostly disappear")

    bottom.bar(x, trips["Deaths per trip"], 0.6, color=GRAY)
    for pos, value in zip(x, trips["Deaths per trip"]):
        bottom.text(pos, value + 0.6, f"{value:.0f}", ha="center", fontsize=9, color=MUTED)
    bottom.set_yticks([])
    bottom.spines["left"].set_visible(False)
    bottom.set_xticks(x, trips.index, fontsize=8.5)
    bottom.set_xlabel("One-way distance (km)")
    _title(bottom, "Birds lost per trip: long hauls are the deadliest")
    for ax in (top, bottom):
        ax.tick_params(length=0)


def late_finishers(km, planned=120):
    """Shortest distance for each finisher cycle. Missing values mean no plan works."""
    fig, ax = plt.subplots(figsize=(10, 3.6))
    works = km.dropna()
    ax.step(works.index, works, where="mid", color=BLUE, linewidth=2)
    ax.plot(works.index, works, "o", color=BLUE, markersize=8, markeredgecolor="white", markeredgewidth=1.5)
    ax.axvspan(works.index.max() + 0.5, km.index.max() + 0.5, color=LIGHT_GRAY, linewidth=0)
    ax.text(
        (works.index.max() + km.index.max() + 1) / 2, works.mean(), "No plan\nworks",
        ha="center", va="center",
    )
    ax.annotate(
        "Planned", (planned, km[planned]), xytext=(0, -20), textcoords="offset points",
        ha="center", color=MUTED,
    )
    ax.set_xticks(km.index[::2])
    ax.set_xlim(km.index.min() - 0.5, km.index.max() + 0.5)
    ax.set_ylim(works.min() - 500, works.max() + 400)
    ax.yaxis.set_major_formatter(lambda value, _: f"{value:,.0f}")
    ax.set_xlabel("Finisher cycle (days)")
    ax.set_ylabel("One-way km per cycle")
    ax.grid(axis="y")
    ax.tick_params(length=0)
    _title(ax, "One late day costs 5%. Five late days leave no workable plan.")
