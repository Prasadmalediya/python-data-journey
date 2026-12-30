# From one bill to a sales forecast

**Should the shop reorder the books that bring in the most money?** That depends on how quickly they sell. In this fictional week, Poetry sold 14 copies at ₹150 each. Travel sold 6 at ₹500 each. Ranking by revenue alone would hide how quickly Poetry moves.

![Two charts comparing copies sold with revenue in rupees](bookshop.png)

Revenue doesn't tell us profit. A reorder decision would also need stock on hand and supplier lead times.

## Run the exercises

Use Python 3.10 or newer. Open a terminal in the extracted project folder. Steps 1–3 use only Python's standard library. For the rest, install the dependencies once.

```
python -m pip install -r requirements.txt
python 01_bill.py
python 02_stock.py
python 03_clean.py
python 04_numpy.py
python 05_sections.py
python 06_chart.py
python 07_forecast.py
python 08_dashboard.py
python check_results.py
```

## Read in order

| Step | Question | Python concept |
|---|---|---|
| [01 · Bill](01_bill.py) | How much is due after 10% off? | Variables, arithmetic, formatted output |
| [02 · Stock](02_stock.py) | What if someone requests four copies and only three remain? | Functions, dictionaries, loops, early returns |
| [03 · Clean orders](03_clean.py) | Which rows need a second look? | CSV files, sets and string methods |
| [04 · Order values](04_numpy.py) | Why is the mean higher than the median? | NumPy arrays and statistics |
| [05 · Section totals](05_sections.py) | Which section leads on each measure? | pandas groupby and sorting |
| [06 · Chart](06_chart.py) | How do we show two units clearly? | Matplotlib subplots and labels |
| [07 · Forecast](07_forecast.py) | Can a model beat repeating yesterday's sales? | scikit-learn, time split and average absolute error |
| [08 · Sales observatory](08_dashboard.py) | How different are weekends? | Interactive 3D charts and buttons |

## What to check

The first two exercises are independent. Steps 3–6 share [orders.csv](orders.csv). Each order has one line in this example. The script keeps the first valid entry for each ID. B05 appears twice and B06 has no quantity. That leaves 14 usable orders worth ₹7,900. Missing quantities stay unresolved. Real multi-item orders would need line IDs too.

The mean is ₹564.29 and the median is ₹500. The ₹1,500 Travel order pulls the mean up. Rerunning step 3 replaces clean.csv, step 5 replaces sections.csv and step 6 redraws the chart. The raw files stay unchanged.

Step 7 uses [daily.csv](daily.csv), a separate fictional 28-day sample starting on Monday. Each row gives the day number, weekend flag (1 for Saturday or Sunday) and copies sold. Day 1 provides the first lag. Days 2–21 train the model. Each of the last seven predictions uses the actual previous day's sales and the known weekend flag. This is a rolling one-day forecast.

| Method | Mean absolute error in copies per day |
|---|---:|
| Repeat yesterday | 4.29 |
| Linear regression | 2.02 |

There are only seven test days and the sample has a strong weekend pattern. Try removing the weekend flag before drawing conclusions.

[Practice guide in Hinglish](PRACTICE.md) · AI-assisted learning examples with fictional data.

## Sales observatory

![Dashboard with four weeks of daily sales](dashboard.png)

Run `python 08_dashboard.py` from a desktop terminal with an interactive Matplotlib backend. Drag the 3D bars to rotate. Click a week or press 1–4 to highlight it and change the line chart. Press 0 to show all weeks. The overview cards and weekly totals stay fixed. The GitHub preview is a still image.

The same 28 days used for the forecast show 151 copies over 8 weekend days and 208 over 20 weekdays. Comparing daily averages gives an 81% weekend lift. That's a reason to test the weekend flag, not evidence that another shop will see the same effect.
