import random

BASE_PRICES = {
    "INFY": 1940,
    "TCS": 3850,
    "RELIANCE": 2940,
    "SBIN": 620
}

def get_spot_price(symbol):
    base = BASE_PRICES[symbol]
    return round(base + random.uniform(-2, 2), 2)

def get_futures_price(symbol):
    spot = get_spot_price(symbol)

    # Force abnormal spread sometimes
    if random.random() < 0.15:   # 15% chance
        premium = random.uniform(10, 15)  # ABNORMAL
    else:
        premium = random.uniform(1, 6)

    return round(spot + premium, 2)

