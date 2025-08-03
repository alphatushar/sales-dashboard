import pandas as pd
import random
from datetime import datetime, timedelta

# Sample categories
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
regions = ["North", "South", "East", "West"]

# Generate 1000 rows
data = []
start_date = datetime(2023, 1, 1)
for _ in range(1000):
    date = start_date + timedelta(days=random.randint(0, 730))  # 2 years of data
    product = random.choice(products)
    region = random.choice(regions)
    quantity = random.randint(1, 10)
    price = random.randint(50, 1000)
    total_sales = quantity * price

    data.append([date.date(), product, region, quantity, price, total_sales])

# Create DataFrame
df = pd.DataFrame(data, columns=["Date", "Product", "Region", "Quantity", "UnitPrice", "TotalSales"])

# Save CSV
df.to_csv("data/sales_data.csv", index=False)
print("Sample sales data generated in data/sales_data.csv")