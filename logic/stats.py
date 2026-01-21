import csv
import os
from statistics import mean, stdev

CSV_FILE = os.path.join("data", "spreads.csv")

def get_spread_stats(symbol, window=20):
    spreads = []

    if not os.path.exists(CSV_FILE):
        return None, None

    with open(CSV_FILE, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["symbol"] == symbol:
                spreads.append(float(row["spread"]))

    # Use only last N values
    spreads = spreads[-window:]

    if len(spreads) < 5:
        return None, None

    return mean(spreads), stdev(spreads)
