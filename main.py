import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from services.price_source import get_spot_price, get_futures_price
from logic.spread_calc import calculate_spread
from logic.csv_logger import log_spread
from logic.stats import get_spread_stats

SYMBOLS = ["INFY", "TCS", "RELIANCE", "SBIN"]
MAX_RUNS = 10

for _ in range(MAX_RUNS):
    print("-" * 70)
    for symbol in SYMBOLS:
        spot = get_spot_price(symbol)
        futures = get_futures_price(symbol)
        spread = calculate_spread(spot, futures)

        log_spread(symbol, spot, futures, spread)

        avg, sd = get_spread_stats(symbol)

        alert = ""
        if avg and sd and spread > avg + 1.2 * sd:

            alert = " 🚨 ABNORMAL SPREAD"

        print(
            f"{symbol:10} | "
            f"Spread: {spread:+6} | "
            f"Avg: {avg if avg else '-':6} | "
            f"SD: {sd if sd else '-':6}"
            f"{alert}"
        )

    time.sleep(3)
