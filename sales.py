import os
import pandas as pd
import matplotlib.pyplot as plt

file = "Sales_Dataset_Cleaned.xlsx"
if not os.path.exists(file):
    print("Copy Sales_Dataset_Cleaned.xlsx into this folder first.")
    raise SystemExit

df = pd.read_excel(file)
df = df.replace("Null", None)
df = df.dropna()
df = df[(df["Clean_Quantity"] > 0) & (df["Clean_Unit_Price"] > 0)]

total = df["Clean_Total_Sales"].sum()
print("Order lines:", len(df))
print("Total sales: EGP {:,.0f}".format(total))
print("Average order: EGP {:,.0f}".format(total / len(df)))

df["Month"] = pd.to_datetime(df["Order_Date"]).dt.strftime("%Y-%m")

plt.figure(figsize=(14, 9))

plt.subplot(2, 2, 1)
df.groupby("Month")["Clean_Total_Sales"].sum().plot(marker="o")
plt.title("Monthly sales")
plt.xticks(rotation=45)

plt.subplot(2, 2, 2)
df.groupby("Clean_Category")["Clean_Total_Sales"].sum().plot(kind="bar")
plt.title("Sales by category")

plt.subplot(2, 2, 3)
df.groupby("Clean_Region")["Clean_Total_Sales"].sum().plot(kind="bar")
plt.title("Sales by region")

plt.subplot(2, 2, 4)
df["Clean_Payment"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment methods")
plt.ylabel("")

plt.tight_layout()
plt.savefig("sales_charts.png")
plt.show()