import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

DB_HOST = "retail-db.cz2u8w2suqeb.ap-south-1.rds.amazonaws.com"
DB_PORT = "5432"
DB_NAME = "retaildb"
DB_USER = "postgres"
DB_PASSWORD = "Jeswanth9888"

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# Pull data back from RDS
df = pd.read_sql("SELECT * FROM retail_transactions", engine)
print("Shape:", df.shape)
print(df.dtypes)

# --- 1. Revenue over time (monthly) ---
monthly_revenue = df.groupby(['Year', 'Month'])['Revenue'].sum().reset_index()
print("\nMonthly Revenue:\n", monthly_revenue)

# --- 2. Top 10 countries by revenue ---
top_countries = df.groupby('Country')['Revenue'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Countries by Revenue:\n", top_countries)

# --- 3. Top 10 best-selling products ---
top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products by Quantity Sold:\n", top_products)

# --- 4. Revenue by day of week ---
dow_revenue = df.groupby('DayOfWeek')['Revenue'].sum().sort_values(ascending=False)
print("\nRevenue by Day of Week:\n", dow_revenue)

# --- 5. Basic customer stats ---
customer_revenue = df.groupby('CustomerID')['Revenue'].sum()
print("\nCustomer Revenue Stats:")
print("Total unique customers:", df['CustomerID'].nunique())
print("Average revenue per customer:", customer_revenue.mean())
print("Top spender revenue:", customer_revenue.max())

# --- Quick visualization to sanity-check ---
monthly_revenue['period'] = monthly_revenue['Year'].astype(str) + '-' + monthly_revenue['Month'].astype(str)
plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue['period'], monthly_revenue['Revenue'], marker='o')
plt.xticks(rotation=45)
plt.title('Monthly Revenue')
plt.tight_layout()
plt.savefig('monthly_revenue_check.png')
print("\nSaved chart to monthly_revenue_check.png")