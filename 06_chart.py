"""Compare two rankings without mixing copies and rupees on one axis."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).parent
summary = pd.read_csv(folder / "sections.csv").sort_values("units", ascending=False)
fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), layout="constrained")
colors = ["#126b68", "#345598", "#a64a23"]

for ax, column, title in zip(axes, ["units", "revenue"], ["Copies sold", "Revenue (Rs)"]):
    bars = ax.barh(summary["section"], summary[column], color=colors, height=0.55)
    ax.invert_yaxis()
    ax.set_title(title, loc="left", weight="bold")
    ax.bar_label(bars, padding=6)
    ax.margins(x=0.22)
    ax.set_xticks([])
    ax.tick_params(length=0)
    for edge in ax.spines.values():
        edge.set_visible(False)

fig.suptitle("One week at the bookshop  /  Sample data", fontsize=15, weight="bold")
fig.savefig(folder / "bookshop.png", dpi=170)
