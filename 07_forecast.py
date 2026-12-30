"""Can a simple model beat yesterday's sales as a forecast?"""

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

daily = pd.read_csv(Path(__file__).with_name("daily.csv"))
# Use only information available before the shop opens.
daily["yesterday"] = daily["copies"].shift(1)
daily = daily.dropna()
train = daily.iloc[:-7]
test = daily.iloc[-7:]

features = ["yesterday", "weekend"]
model = LinearRegression()
model.fit(train[features], train["copies"])
predictions = model.predict(test[features])

print("Average error in copies per day (lower is better)")
print("Repeat yesterday:", round(mean_absolute_error(test["copies"], test["yesterday"]), 2))
print("Linear regression:", round(mean_absolute_error(test["copies"], predictions), 2))
