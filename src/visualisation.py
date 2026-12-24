import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
from data_collection import ftse

ftse["Date"] = pd.to_datetime(ftse["Date"])

fig, (ax_line, ax_scatter) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Top subplot: daily return line
ax_line.plot(ftse["Date"], ftse["Daily_Return"])
ax_line.set_title("FTSE 100 Daily Returns (2010-2020)")
ax_line.set_ylabel("Daily Return (%)")
ax_line.axhline(y=0, color="red", linestyle="--")

# Bottom subplot: scatter of daily returns
ax_scatter.scatter(ftse["Date"], ftse["Daily_Return"], alpha=0.5, s=12)
ax_scatter.set_title("FTSE 100 Daily Returns Scatter")
ax_scatter.set_xlabel("Date")
ax_scatter.set_ylabel("Daily Return (%)")
ax_scatter.axhline(y=0, color="red", linestyle="--")

# Show a tick and label for every single year
ax_scatter.xaxis.set_major_locator(mdates.YearLocator(1))
ax_scatter.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

plt.tight_layout()
plt.show()
