import pandas as pd
import matplotlib.pyplot as plt

#Load dataset
df = pd.read_csv("../data/sales_data.csv")

#Data Cleaning

df["Date"] = pd.to_datetime(df["Date"])

#Create Revenue column

df["Revenue"] = df["Quantity"] * df["Price"]

#Extract month

df["Month"] = df["Date"].dt.month

#Monthly revenue

monthly_sales = df.groupby("Month")["Revenue"].sum()

#Top products

top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)

print("\nTop Products by Revenue")
print(top_products)

print("\nMonthly Sales Revenue")
print(monthly_sales)

#Visualization

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")

# Save chart

plt.savefig("../images/monthly_sales.png")

plt.show()