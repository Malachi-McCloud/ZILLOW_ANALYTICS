import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Zillow dataset
df = pd.read_csv("data/ZHVI_SingleFamily.csv")


# Create our unique geo key (RegionID + StateName)
df["geo_uid"] = df["RegionID"].astype(str) + "_" + df["StateName"]

# Target Virginia Cities
target_cities = ["Virginia Beach", "Norfolk", "Alexandria", "Fredricksburg", "Quantico"]
va_df = df[(df["StateName"] == "VA") & (df["RegionName"].isin(target_cities))]

# Identify monthly columns
date_cols = [c for c in df.columns if c[:4].isdigit() and "-" in c]

# Reshape into tidy time-series data making one row per city per month
tidy = va_df.melt(
    id_vars = ["geo_uid", "RegionName", "StateName"],
    value_vars = date_cols,
    var_name="Date",
    value_name = "HomeValue"
)

tidy["Date"] = pd.to_datetime(tidy["Date"], errors = "coerce")

# Year over Year Growth
tidy = tidy.sort_values(["geo_uid", "Date"])
tidy["YoY_change_pct"] = tidy.groupby("geo_uid")["HomeValue"].pct_change(periods=12) * 100


# snapshot (latest month value + YoY growth)
latest_date = tidy["Date"].max()
latest = tidy[tidy["Date"] == latest_date]

# Bar Chart YoY Growth by city
sns.set(style="whitegrid")
plt.figure(figsize=(10,6))
sns.barplot(data=latest, x="RegionName", y="YoY_change_pct", palette="viridis")
plt.title(f"Year-over-Year Change (%) - {latest_date.date()}")
plt.xlabel("City")
plt.ylabel("YoY Change (%)")
plt.tight_layout()
plt.savefig("outputs/va_cities_yoy_bar.png", dpi=150)

# Part 2 Affordability Rating
avg_values = tidy.groupby("RegionName")["HomeValue"].mean().sort_values()
avg_df = avg_values.reset_index()

# Horizontal bar chart - avg home val
plt.figure(figsize=(10,6))
sns.barplot(data=avg_df, x="HomeValue", y="RegionName", palette="mako")
plt.title("Average Home Value by City (2000–2025)")
plt.xlabel("Average Median Home Value (USD)")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("outputs/va_cities_affordability.png", dpi=150)

# Added Section for YoY grow for last 10 years and last year

from datetime import datetime

# Cutoff dates
cutoff_10yr = pd.to_datetime("2015-01-01") # 10 years
cutoff_1yr = tidy["Date"].max() - pd.DateOffset(years=1) # 1 year

# Last 10 years
tidy_10yr = tidy[tidy["Date"] >= cutoff_10yr].copy()
tidy_10yr = tidy_10yr.sort_values(["geo_uid", "Date"])
tidy_10yr["YoY_change_pct"] = tidy_10yr.groupby("geo_uid")["HomeValue"].pct_change(periods=12) * 100

latest_10yr = tidy_10yr[tidy_10yr["Date"] == tidy_10yr["Date"].max()]

# create visualization for 10 year
plt.figure(figsize=(10,6))
sns.barplot(data=latest_10yr, x="RegionName", y="YoY_change_pct", palette="viridis")
plt.title(f"YoY Change (%) — Last 10 Years (Latest {latest_10yr['Date'].max().date()})")
plt.xlabel("City")
plt.ylabel("YoY Change (%)")
plt.tight_layout()
plt.savefig("outputs/va_cities_yoy_last10.png", dpi=150)

# Last year
tidy_1yr = tidy[tidy["Date"] >= cutoff_1yr].copy()
tidy_1yr = tidy_1yr.sort_values(["geo_uid", "Date"])
tidy_1yr["YoY_change_pct"] = tidy_1yr.groupby("geo_uid")["HomeValue"].pct_change(periods=12) * 100

latest_1yr = tidy_1yr[tidy_1yr["Date"] == tidy_1yr["Date"].max()]

# create visualization for 1 year yoy change pct
plt.figure(figsize=(10,6))
sns.barplot(data=latest_1yr, x="RegionName", y="YoY_change_pct", palette="mako")
plt.title(f"YoY Change (%) — Last Year (Latest {latest_1yr['Date'].max().date()})")
plt.xlabel("City")
plt.ylabel("YoY Change (%)")
plt.tight_layout()
plt.savefig("outputs/va_cities_yoy_last1.png", dpi=150)