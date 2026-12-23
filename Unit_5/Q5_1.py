# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-12-01", periods=15).astype(str),
    "Region": ["North","South","East","West","North","South","East","West","North","South","East","West","North","South","East"],
    "Category": ["Electronics","Clothing","Food","Electronics","Clothing","Food","Electronics","Clothing","Food","Electronics","Clothing","Food","Electronics","Clothing","Food"],
    "Product": ["Phone","Shirt","Rice","Laptop","Jeans","Oil","Tablet","Shoes","Wheat","Mouse","Jacket","Tea","Keyboard","Dress","Sugar"],
    "Units_Sold": [2,3,5,1,2,4,2,np.nan,6,3,1,5,2,4,3],
    "Unit_Price": [15000,800,60,55000,1200,140,12000,2200,55,500,1800,250,900,np.nan,50]
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add 2 duplicate rows

print("Original rows:", len(df))
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("Rows after removing duplicates:", len(df))
print("\nCleaned data (first 5 rows):")
print(df.head().to_string(index=False))
print("\nRegion summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nCategory summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nDescribe:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))
print("\nSelected using loc:", df.loc[0, "Product"])
print("Selected using iloc:", df.iloc[1, 2])
