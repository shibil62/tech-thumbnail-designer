#!/usr/bin/env python3
"""Generate a glowing data-story graph (exponential curve or staircase) for thumbnails.

Example:
  python make_graph.py --style exp --label-start "3 sec" --label-end "17 hrs" --out graph.png
"""
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--style", choices=["exp", "stairs"], default="exp")
    p.add_argument("--label-start", default="")
    p.add_argument("--label-end", default="")
    p.add_argument("--years", default="2027,2028,2029,2030", help="stairs labels, comma separated")
    p.add_argument("--accent", default="#FF3B30")
    p.add_argument("--bg", default="#000000")
    p.add_argument("--out", default="graph.png")
    a = p.parse_args()

    fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor=a.bg)
    ax = fig.add_axes([0.06, 0.1, 0.88, 0.8], facecolor=a.bg)
    for s in ax.spines.values():
        s.set_color("#444")
    ax.set_xticks([]); ax.set_yticks([])

    if a.style == "exp":
        x = np.linspace(0, 1, 300)
        y = np.exp(5 * x) / np.exp(5)
        for lw, al in [(14, .08), (9, .12), (5, .25)]:       # glow
            ax.plot(x, y, color="white", lw=lw, alpha=al, solid_capstyle="round")
        ax.plot(x, y, color="white", lw=3)
        rng = np.random.default_rng(3)
        xs = np.sort(rng.uniform(0, .95, 22)); ys = np.exp(5 * xs) / np.exp(5)
        ax.scatter(xs, ys + rng.normal(0, .01, 22), s=14, c="#f5c242", alpha=.8, zorder=3)
        for s, al in [(2600, .10), (1400, .2), (600, .45)]:  # hot point
            ax.scatter([1], [1], s=s, color=a.accent, alpha=al, zorder=4)
        ax.scatter([1], [1], s=120, color="white", zorder=5)
        ax.set_xlim(-.02, 1.06); ax.set_ylim(-.05, 1.6)
        if a.label_start:
            ax.text(0.01, 0.1, a.label_start, color="white", fontsize=26, weight="bold")
        if a.label_end:
            ax.text(0.80, 1.07, a.label_end, color="white", fontsize=26, weight="bold")
    else:
        years = a.years.split(",")
        n = len(years)
        xs, ys = [], []
        for i in range(n):
            xs += [i, i + 1]; ys += [i ** 1.6, i ** 1.6]
        ax.plot(xs, ys, color="white", lw=4, drawstyle="steps-post")
        for i, yr in enumerate(years):
            ax.text(i + .5, i ** 1.6 - .5, yr, color="white", fontsize=30,
                    family="serif", weight="bold", ha="center", va="top")
        ax.set_xlim(-.2, n + .2); ax.set_ylim(-1.5, n ** 1.6)

    fig.savefig(a.out, facecolor=a.bg)
    print("saved", a.out)


if __name__ == "__main__":
    main()
