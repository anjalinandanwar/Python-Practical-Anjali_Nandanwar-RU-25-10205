"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 5
Question Number: 5.1
"""

import numpy as np
import pandas as pd


def main() -> None:
    data = {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 101, 102],
        "Date": pd.date_range("2026-11-01", periods=17, freq="D").strftime("%Y-%m-%d").tolist(),
        "Region": ["North", "South", "East", "West", "North", None, "East", "West", "South", "North", "East", "West", "North", "South", "East", "North", "South"],
        "Category": ["Electronics", "Furniture", "Office", "Electronics", None, "Office", "Furniture", "Electronics", "Office", "Furniture", "Electronics", "Office", "Electronics", "Furniture", "Office", "Electronics", "Furniture"],
        "Product": ["Mouse", "Desk", "Pen Set", "Monitor", "Keyboard", "Folder", "Chair", "Laptop", "Stapler", "Table", "Webcam", "Markers", "Headset", "Sofa", "Notebook", "Mouse", "Desk"],
        "Units_Sold": [5, 2, 20, 3, np.nan, 15, 4, 1, 12, np.nan, 6, 10, 8, 1, 25, 5, 2],
        "Unit_Price": [500.0, 4500.0, 80.0, 12000.0, 1500.0, np.nan, 3200.0, 55000.0, 150.0, 6000.0, 1800.0, 90.0, 1200.0, np.nan, 120.0, 500.0, 4500.0],
    }

    df = pd.DataFrame(data)
    df = df.drop_duplicates(subset=["Order_ID", "Product"], keep="first").copy()

    for col in ["Region", "Category"]:
        df[col] = df[col].fillna(df[col].mode()[0])
    for col in ["Units_Sold", "Unit_Price"]:
        df[col] = df[col].fillna(df[col].median())

    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    high_value = df.loc[df["Total_Sales"] >= 5000, ["Order_ID", "Region", "Category", "Total_Sales"]]
    preview_slice = df.iloc[:5, :4]

    print("--- Cleaned Preview (iloc) ---")
    print(preview_slice)
    print("\n--- High-Value Orders (loc) ---")
    print(high_value)
    print("\n--- Summary by Region ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- Summary by Category ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- Describe ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())


if __name__ == "__main__":
    main()