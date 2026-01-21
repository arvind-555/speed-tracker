import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "data/spreads.csv"
SYMBOL = "RELIANCE"

df = pd.read_csv(CSV_FILE)
df = df[df["symbol"] == SYMBOL]

df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values("timestamp")

mean_spread = df["spread"].mean()
std_spread = df["spread"].std()

upper_band = mean_spread + 2 * std_spread
lower_band = mean_spread - 2 * std_spread

plt.figure()

plt.plot(df["timestamp"], df["spread"], label="Spread")
plt.axhline(mean_spread, linestyle="--", label="Mean")
plt.axhline(upper_band, linestyle="--", label="+2 SD")
plt.axhline(lower_band, linestyle="--", label="-2 SD")

# Highlight abnormal points
abnormal = df[df["spread"] > upper_band]
plt.scatter(abnormal["timestamp"], abnormal["spread"], color="red", label="Abnormal")

plt.title(f"Spread Analysis for {SYMBOL}")
plt.xlabel("Time")
plt.ylabel("Spread")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
