import matplotlib.pyplot as plt
from data_collection import ftse

plt.figure(figsize=(12,6))

plt.plot(ftse["Date"], ftse["Daily_Return"])

plt.title("FTSE 1OO Daily Returns (2010-2020)")
plt.xlabel("Date")
plt.ylabel("Daily Return (%)")

plt.axhline(y=0, color="red", linestyle="--")
import matplotlib.pyplot as plt
from data_collection import ftse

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

plt.tight_layout()
plt.show()