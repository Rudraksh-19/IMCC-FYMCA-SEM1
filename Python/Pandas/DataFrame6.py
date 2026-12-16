# Grouping and aggregation

import pandas as pd

df = pd.read_csv("sales.csv")
print(df)

category_sales = df.groupby("Category")["Revenue"].sum()
print(category_sales)

# Calculate total quantity sold category 
category_qty = df.groupby("Category")["Quantity"].sum()
print(category_qty)

# Calculate multiple aggregate values 
category_report = df.groupby("Category").agg(
    Total_ord = ("OrderID","count"),
    Total_qty = ("Quantity","sum"),
    Total_rev=("Revenue","sum"),
    Avg_order_revenue=("Revenue","mean"),
    Avg_Unit_price=("Price","mean")
)
print(category_report.round(2))

# Overall sales summary
print("Total Revenue : ",df["Revenue"].sum())
print("Total Quantity sold : ", df["Quantity"].sum())
print("Average revenur per order : ",df["Revenue"].mean())
print("Highest order revenur : ",df["Revenue"].max())
print("Highest order revenur : ",df["Revenue"].min())
print("Total orders : ",df["OrderID"].count())

