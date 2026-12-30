"""What is a typical order worth? Run 03_clean.py first."""

from pathlib import Path
import numpy as np

file = Path(__file__).with_name("clean.csv")
# Columns 3 and 4 hold quantity and unit price (counting from zero).
units, prices = np.loadtxt(file, delimiter=",", skiprows=1, usecols=(3, 4), unpack=True)
values = units * prices

print(f"Mean order: Rs {values.mean():.2f}")
print(f"Median order: Rs {np.median(values):.2f}")
print(f"Largest order: Rs {values.max():.2f}")
