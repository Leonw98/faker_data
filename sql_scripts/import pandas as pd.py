import pandas as pd
import random
import os

# Path to your data folder
data_path = r"C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\data"

# Load CSVs
orders = pd.read_csv(os.path.join(data_path, "clean_orders.csv"))
salespeople = pd.read_csv(os.path.join(data_path, "clean_salespeople.csv"))

# Assign each order a random salesperson_id
orders["salesperson_id"] = orders["order_id"].apply(
    lambda x: random.choice(salespeople["salesperson_id"].tolist())
)

# Save enriched orders back to CSV
orders.to_csv(os.path.join(data_path, "clean_orders_with_salespeople.csv"), index=False)

print("✅ clean_orders_with_salespeople.csv created with salesperson assignments")