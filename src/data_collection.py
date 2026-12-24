from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
csv_path = PROJECT_ROOT / "data" / "ftse100data.csv"

ftse = pd.read_csv(csv_path)
ftse["Date"] = pd.to_datetime(ftse["Date"], dayfirst=True)

price_columns = ["Price", "Open", "High", "Low"]
for column in price_columns:
    ftse[column] = ftse[column].str.replace(",","").astype(float)

ftse = ftse.sort_values("Date").reset_index(drop=True)

ftse["Daily_Return"] = ftse["Price"].pct_change() * 100
 
largest_gains = ftse.nlargest(10, "Daily_Return")
largest_losses = ftse.nsmallest(10, "Daily_Return")

ftse["Rolling_Volatility"] = (
    ftse["Daily_Return"].rolling(window=20).std()
)

highest_volatility = ftse.nlargest(10, "Rolling_Volatility")

ftse_2016 = ftse[(ftse["Date"] >= "2016-01-01") & (ftse["Date"] <= "2016-12-31")]



