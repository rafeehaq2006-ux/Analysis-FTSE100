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
 

print(ftse["Daily_Return"].describe())