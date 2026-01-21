import csv
import os
from datetime import datetime

CSV_FILE = os.path.join("data", "spreads.csv")

def log_spread(symbol, spot, futures, spread):
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)

        # Write header only once
        if not file_exists:
            writer.writerow(["timestamp", "symbol", "spot", "futures", "spread"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            symbol,
            spot,
            futures,
            spread
        ])
