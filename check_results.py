"""Run after steps 3 to 6 with the original sample data."""

import csv
from pathlib import Path

folder = Path(__file__).parent
with open(folder / "clean.csv", newline="") as file:
    orders = list(csv.DictReader(file))

ids = [row["order_id"] for row in orders]
assert len(ids) == len(set(ids)) == 14
assert "B06" not in ids
assert sum(int(row["units"]) * int(row["price"]) for row in orders) == 7900

with open(folder / "sections.csv", newline="") as file:
    totals = {}
    for row in csv.DictReader(file):
        totals[row["section"]] = (int(row["units"]), int(row["revenue"]))

assert totals == {"Mystery": (8, 2800), "Poetry": (14, 2100), "Travel": (6, 3000)}
assert (folder / "bookshop.png").stat().st_size > 0
print("Sample order counts, revenue, section totals and chart file checked.")
