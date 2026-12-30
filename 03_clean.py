"""Read a sales export. Keep the original file and flag uncertain rows."""

import csv
from pathlib import Path

folder = Path(__file__).parent
seen = set()
clean = []
issues = []

with open(folder / "orders.csv", newline="", encoding="utf-8") as source:
    for row in csv.DictReader(source):
        order = row["order_id"]
        if order in seen:
            issues.append((order, "Repeated order ID"))
            continue
        if not row["units"].strip():
            issues.append((order, "Missing quantity"))
            continue

        seen.add(order)
        row["section"] = row["section"].strip().title()
        clean.append(row)

with open(folder / "clean.csv", "w", newline="", encoding="utf-8") as output:
    writer = csv.DictWriter(output, fieldnames=["order_id", "day", "section", "units", "price"])
    writer.writeheader()
    writer.writerows(clean)

print("Rows kept:", len(clean))
for order, reason in issues:
    print(order, reason)
