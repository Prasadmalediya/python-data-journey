"""Drag the 3D chart to rotate. Press 1–4 to focus a week, 0 to reset."""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.widgets import Button

folder = Path(__file__).parent
data = pd.read_csv(folder / "daily.csv")
data["week"] = (data.day - 1) // 7 + 1
data["weekday"] = (data.day - 1) % 7
weeks = data.pivot(index="week", columns="weekday", values="copies")
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# One colour per week, shared by the 3D chart and the weekly totals.
colors = ["#4cf4de", "#51baff", "#a695ff", "#ffac69"]
ink, muted, panel = "#f0f6ff", "#9aafc9", "#101d32"
fig = plt.figure(figsize=(14, 8), facecolor="#060d1c")
fig.subplots_adjust(left=0, right=1)
plt.rcParams.update({"text.color": ink, "font.family": "DejaVu Sans"})


def label(x, y, text, size, color=ink, weight="normal"):
    return fig.text(x, y, text, fontsize=size, color=color, weight=weight)


def card(x, y, width, height):
    box = fig.add_axes([x, y, width, height], facecolor=panel)
    box.set_xticks([])
    box.set_yticks([])
    for line in box.spines.values():
        line.set_color("#20324b")
    return box


label(.04, .929, "BOOKSHOP   /   Sales observatory", 23, weight="bold")
label(.755, .937, "28 DAYS    /    FICTIONAL DATA", 11, colors[0], "bold")

weekday = data.loc[data.weekend == 0, "copies"].mean()
weekend = data.loc[data.weekend == 1, "copies"].mean()
metrics = [
    ("TOTAL COPIES", str(data.copies.sum())),
    ("WEEKDAY AVG", f"{weekday:.1f}"),
    ("WEEKEND AVG", f"{weekend:.1f}"),
    ("WEEKEND LIFT", f"+{100 * (weekend / weekday - 1):.0f}%"),
]
for i, (title, value) in enumerate(metrics):
    x = .04 + .235 * i
    card(x, .746, .217, .13)
    label(x + .018, .832, title, 10, muted, "bold")
    label(x + .018, .767, value, 26, colors[i], "bold")

card(.04, .10, .60, .615)
label(.062, .665, "Daily copies sold", 15, weight="bold")
label(.405, .667, "DRAG TO ROTATE", 10, muted)
space = fig.add_axes([.043, .155, .59, .49], projection="3d")
space.set_facecolor(panel)
space.set_box_aspect((2.2, 1.15, .82), zoom=1.20)
space.view_init(elev=25, azim=-62)
space.set_xticks(range(7), days)
space.set_yticks(range(4), ["W1", "W2", "W3", "W4"])
space.set_zticks([0, 10, 20])
space.set_zlim(0, 25)
space.tick_params(colors=muted, labelsize=9, pad=0)
for axis in (space.xaxis, space.yaxis, space.zaxis):
    axis.set_pane_color((.06, .12, .20, 1))
    axis.line.set_color("#456080")
plt.rcParams["grid.color"] = "#2c455c"
space.grid(False)

# A faint floor grid keeps the positions readable as the view turns.
for x in range(7):
    space.plot([x, x], [-.4, 3.4], [0, 0], color="#324665")
for y in range(4):
    space.plot([-.35, 6.35], [y, y], [0, 0], color="#324665")

bars = []
for week, row in weeks.iterrows():
    group = []
    for day, count in row.items():
        bar = space.bar3d(day - .24, week - 1.22, 0, .48, .44, count,
                          color=colors[week - 1], edgecolor=colors[week - 1], linewidth=.55)
        group.append(bar)
    bars.append(group)

card(.657, .407, .305, .308)
label(.677, .665, "Weekly totals", 15, weight="bold")
for i, total in enumerate(weeks.sum(axis=1)):
    y = .605 - .052 * i
    label(.677, y, f"W{i + 1}", 11, colors[i], "bold")
    strip = fig.add_axes([.716, y, .178, .014])
    strip.barh(0, total, color=colors[i])
    strip.set_xlim(0, 100)
    strip.axis("off")
    label(.91, y, str(total), 11, ink, "bold")

card(.657, .10, .305, .285)
selection = label(.677, .33, "", 15, weight="bold")
trend = fig.add_axes([.691, .165, .244, .127], facecolor=panel)


def select(week):
    for number, group in enumerate(bars, start=1):
        for bar in group:
            bar.set_alpha(1 if week in (0, number) else .09)
    series = weeks.mean() if week == 0 else weeks.loc[week]
    selection.set_text("Average by day" if week == 0 else f"Week {week}  /  daily copies")
    trend.clear()
    trend.plot(days, series, color=colors[max(week - 1, 0)], marker="o", lw=2)
    trend.set_ylim(0, 26)
    trend.set_yticks([0, 10, 20])
    trend.tick_params(colors=muted, length=0, labelsize=9)
    trend.spines[:].set_visible(False)
    trend.grid(axis="y", color="#2c455c")
    fig.canvas.draw_idle()


buttons = []
for i, name in enumerate(["All weeks", "Week 1", "Week 2", "Week 3", "Week 4"]):
    area = fig.add_axes([.062 + .112 * i, .121, .096, .047])
    button = Button(area, name, color="#1a3049", hovercolor="#385778")
    button.label.set_color(ink if i == 0 else colors[i - 1])
    button.on_clicked(lambda event, week=i: select(week))
    buttons.append(button)


def handle_key(event):
    if event.key in ["0", "1", "2", "3", "4"]:
        select(int(event.key))


label(.04, .045, "Weekend lift compares average copies per day. All four headline figures cover the full 28 days.", 10, muted)
fig.canvas.mpl_connect("key_press_event", handle_key)
select(0)
if __name__ == "__main__":
    fig.savefig(folder / "dashboard.png", dpi=135)
    plt.show()
