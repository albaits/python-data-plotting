"""Shared look for every chart in this repository."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt

FOLDER = Path(__file__).parent
GREY = "#A1AAB6"   # the "before" bar
NAVY = "#1E3A5F"   # the "after" bar, the one to look at
TEXT = "#0F172A"
MUTED = "#475569"


def read_csv(name):
    """Return the rows of data/<name> as a list of dictionaries."""
    with open(FOLDER / "data" / name, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def before_after_chart(labels, values, title, subtitle, value_format, source, filename):
    """Draw two bars, write the value on top of each one, and save a PNG."""
    fig, ax = plt.subplots(figsize=(7, 5))

    bars = ax.bar(labels, values, width=0.5, color=[GREY, NAVY])
    ax.bar_label(bars, labels=[value_format.format(v) for v in values],
                 padding=5, fontsize=14, fontweight="bold", color=TEXT)

    # The bars already carry their numbers, so the y-axis is not needed.
    ax.set_yticks([])
    ax.set_ylim(0, max(values) * 1.12)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="x", length=0, labelsize=12, labelcolor=TEXT)

    fig.text(0.06, 0.94, title, fontsize=15, fontweight="bold", color=TEXT)
    fig.text(0.06, 0.885, subtitle, fontsize=11, color=MUTED)
    fig.text(0.06, 0.03, source, fontsize=9, color=MUTED)
    fig.subplots_adjust(left=0.06, right=0.94, top=0.84, bottom=0.14)

    save(fig, filename)


def save(fig, filename):
    path = FOLDER / "figures" / filename
    fig.savefig(path, dpi=160, facecolor="white")
    plt.close(fig)
    print("Saved", path.relative_to(FOLDER))
