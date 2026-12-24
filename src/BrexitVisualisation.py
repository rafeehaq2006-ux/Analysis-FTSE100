import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from data_collection import ftse

brexit_period = ftse[
    (ftse["Date"] >= "2016-05-01") &
    (ftse["Date"] <= "2016-09-30")
]

plt.figure(figsize=(12, 6))

plt.plot(
    brexit_period["Date"],
    brexit_period["Rolling_Volatility"]
)

plt.axvline(
    pd.Timestamp("2016-06-23"),
    color="red",
    linestyle="--",
    label="EU Referendum"
)

plt.title("FTSE 100 Rolling Volatility Around Brexit")
plt.xlabel("Date")
plt.ylabel("20-Day Rolling Standard Deviation (%)")
plt.legend()

plt.show()