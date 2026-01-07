import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Load Dataset
# -----------------------------
try:
    df = pd.read_csv("data/sales_data.csv")
    df.columns = df.columns.str.replace(" ", "_").str.lower()
    print("Dataset loaded successfully")

    print(df.columns.to_list())
except FileNotFoundError:
    print("Error: Dataset not found")
    exit()

# -----------------------------
# 2. Data Exploration
# -----------------------------
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# 3. Data Cleaning
# -----------------------------
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

# Convert Date column
df['date'] = pd.to_datetime(df['date'])
df['Month'] = df['date'].dt.month

# -----------------------------
# 4. Analysis 
# -----------------------------

# standardize column names to avoid KeyError
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# create Month column
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month

# detect correct sales column automatically
if 'total_sales' in df.columns:
    sales_col = 'total_sales'
elif 'total_sale' in df.columns:
    sales_col = 'total_sale'
elif 'sales' in df.columns:
    sales_col = 'sales'
else:
    raise KeyError("No sales column found. Expected 'total_sales' or 'total_sale' or 'sales'.")

# total sales
total_sales = df[sales_col].sum()
print("\nTotal sales:", total_sales)

# sales by product
category_sales = df.groupby('product')[sales_col].sum()

# monthly sales
monthly_sales = df.groupby('month')[sales_col].sum()

# -----------------------------
# 5. Visualization
# -----------------------------

# make sure folder exists
import os
os.makedirs("visualizations", exist_ok=True)

# Bar Chart - Sales by Product
plt.figure()
category_sales.plot(kind='bar')
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.show()

# Line Chart - Monthly Sales Trend
plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("visualizations/monthly_sales_trend.png")
plt.show()

# Pie Chart - Sales Distribution
plt.figure()
category_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Distribution by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.show()

print("\nCharts generated and saved successfully")







