import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load subset for performance
df = pd.read_csv("online_retail.csv")

# Your code starts here
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

country_revenue = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)

print("Country Revenue (GBP):")
for country, revenue in country_revenue.items():
    print(f" - {country}: {revenue:.2f}")

plt.figure(figsize=(12, 6))
sns.barplot(x=country_revenue.values, y=country_revenue.index, palette="viridis")
plt.title("Total Revenue by Country")
plt.xlabel("Revenue (GBP)")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

freq_products = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(10)

print ("TOP 10 Most Frequently Purchased Products:")
for description, quantity in freq_products.items():
    print(f" - {description}: {quantity}")

plt.figure(figsize=(12,6))
sns.barplot(x=freq_products.values, y=freq_products.index)
plt.title("TOP 10 Most Frequently Purchased Products:")
plt.xlabel("Quantity")
plt.ylabel("Description")
plt.tight_layout()
plt.show()

print(type(df["InvoiceDate"][1]))
print(df["InvoiceDate"][1])

df["Month"] = [mystr.split(".")[1] for mystr in df["InvoiceDate"]]
monthly_revenue = df.groupby("Month")["Revenue"].sum()
plt.figure(figsize=(12,6))
plt.plot(monthly_revenue.index, monthly_revenue.values)
plt.title("Monthly revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

