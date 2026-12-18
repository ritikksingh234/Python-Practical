# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 5
# Question Number: 5.1

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
csv_path = folder / "sales_data.csv"
clean_path = folder / "cleaned_sales_data.csv"

data = [
    ["O1001", "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
    ["O1002", "2026-11-02", "South", "Furniture", "Chair", 2, 2500],
    ["O1003", "2026-11-03", "East", "Electronics", "Keyboard", 4, 900],
    ["O1004", "2026-11-04", "West", "Stationery", "Notebook", 10, 50],
    ["O1005", "2026-11-05", "North", "Furniture", "Desk", 1, 6500],
    ["O1006", "2026-11-06", "South", "Electronics", "Monitor", 2, 8500],
    ["O1007", "2026-11-07", "East", "Stationery", "Pen", 20, 15],
    ["O1008", "2026-11-08", "West", "Electronics", "Headphones", 3, 1200],
    ["O1009", "2026-11-09", "North", "Stationery", "File", None, 40],
    ["O1010", "2026-11-10", "South", "Furniture", "Table", 1, None],
    ["O1011", "2026-11-11", "East", "Electronics", "Webcam", 2, 1800],
    ["O1012", "2026-11-12", "West", "Stationery", "Marker", 8, 30],
    ["O1013", "2026-11-13", "North", "Electronics", "USB Drive", 5, 650],
    ["O1014", "2026-11-14", "South", "Furniture", "Shelf", 2, 2200],
    ["O1015", "2026-11-15", "East", "Stationery", "Diary", 4, 180],
    ["O1001", "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
    ["O1002", "2026-11-02", "South", "Furniture", "Chair", 2, 2500]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]

if not csv_path.exists():
    pd.DataFrame(data, columns=columns).to_csv(csv_path, index=False)

df = pd.read_csv(csv_path)
print("--- ORIGINAL DATA ---")
print(df.to_string(index=False))
print("\nMissing values before cleaning:")
print(df.isna().sum())

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode().iloc[0])
df["Category"] = df["Category"].fillna(df["Category"].mode().iloc[0])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n--- CLEANED DATA ---")
print(df.to_string(index=False))
print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\n--- LOC FILTER: North region ---")
print(df.loc[df["Region"] == "North"].to_string(index=False))
print("\n--- ILOC: First five rows ---")
print(df.iloc[:5].to_string(index=False))

print("\n--- GROUPED SUMMARY BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- GROUPED SUMMARY BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all").to_string())

df.to_csv(clean_path, index=False)
print(f"\nCleaned dataset saved to: {clean_path.name}")
