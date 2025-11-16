import pandas as pd

# Load the Zillow CSV
df = pd.read_csv("data/ZHVI_SingleFamily.csv")

# Peek at the first few rows
print(df.head())
print(df.columns[:10]) # first 10 columns


# Normalize geography by building a unique geo key
df["geo_uid"] = df["RegionID"].astype(str) + "_" + df["StateName"]

# Verify the key works
print(df["geo_uid"].nunique(), "unique IDs out of", len(df))

# Filter for Virginia cities
target_cities = ["Virginia Beafch", "Norfolk", "Alexandria", "Arlignton", "Fredricksburg", "Quantico"]
va_df = df[(df["StateName"] == "VA") & (df["RegionName"].isin(target_cities))]

# Print the filtered cities
print(va_df[["RegionName", "StateName", "geo_uid"]])

# Change the format into a time-series based on the monthly dates

date_cols = [c for c in df.columns if c[:4].isdigit() and "-" in c]

tidy = va_df.melt(
    id_vars = ["geo_uid", "RegionName", "StateName"],
    value_vars = date_cols,
    var_name = "Date",
    value_name = "HomeValue"
)

tidy["Date"] = pd.to_datetime(tidy["Date"], errors = "coerce")