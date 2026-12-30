"""Does the section selling the most books also earn the most revenue?"""

from pathlib import Path
import pandas as pd

folder = Path(__file__).parent
sales = pd.read_csv(folder / "clean.csv")
sales["revenue"] = sales["units"] * sales["price"]

summary = sales.groupby("section")[["units", "revenue"]].sum()
print(summary.sort_values("units", ascending=False))
print("Most copies:", summary["units"].idxmax())
print("Highest revenue:", summary["revenue"].idxmax())
summary.to_csv(folder / "sections.csv")
