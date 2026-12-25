"""Commits per day to my website, read live from the public GitHub API."""
import json
from collections import Counter
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from plot_style import MUTED, NAVY, TEXT, save

URL = "https://api.github.com/repos/albaits/albaits.github.io/commits?per_page=100&page={}"
WIB = timezone(timedelta(hours=7))  # Surabaya time


def commit_dates():
    """Ask GitHub page by page (100 commits each) and return one date per commit."""
    dates = []
    page = 1
    while True:
        with urlopen(URL.format(page)) as response:
            commits = json.load(response)
        for commit in commits:
            text = commit["commit"]["author"]["date"].replace("Z", "+00:00")
            dates.append(datetime.fromisoformat(text).astimezone(WIB).date())
        if len(commits) < 100:
            return dates
        page += 1


def main():
    per_day = Counter(commit_dates())
    days = sorted(per_day)
    counts = [per_day[day] for day in days]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(days, counts, width=0.7, color=NAVY)
    ax.bar_label(bars, padding=3, fontsize=10, color=TEXT)

    ax.set_xlim(days[0] - timedelta(days=1), days[-1] + timedelta(days=1))
    ax.set_ylim(0, max(counts) * 1.15)
    ax.set_yticks([])
    locator = mdates.AutoDateLocator(minticks=3, maxticks=8)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="x", labelcolor=TEXT)

    fig.text(0.05, 0.93, f"{sum(counts)} commits to my website on {len(days)} days",
             fontsize=15, fontweight="bold", color=TEXT)
    fig.text(0.05, 0.03, f"Source: GitHub API, {datetime.now(WIB):%d %b %Y}", fontsize=9, color=MUTED)
    fig.subplots_adjust(left=0.05, right=0.95, top=0.86, bottom=0.16)
    save(fig, "03_github_commits.png")


if __name__ == "__main__":
    main()
