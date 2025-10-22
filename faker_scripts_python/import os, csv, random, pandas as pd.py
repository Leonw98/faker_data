import pandas as pd, random
from faker import Faker

fake = Faker()

# Load customers (and suppliers if you want)
customers = pd.read_csv(r"C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\data\clean_customers.csv")
suppliers = pd.read_csv(r"C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\data\clean_suppliers.csv")

# Unique countries across both
countries = pd.concat([customers['country'], suppliers['country']]).unique().tolist()
random.shuffle(countries)

NUM_SALESPEOPLE = 100

# Split countries into chunks
chunks = [[] for _ in range(NUM_SALESPEOPLE)]
for i, country in enumerate(countries):
    chunks[i % NUM_SALESPEOPLE].append(country)
    
salespeople = []
for sid in range(1, NUM_SALESPEOPLE + 1):
    salespeople.append({
        "salesperson_id": sid,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "territories": ", ".join(chunks[sid-1]),  # multiple countries per rep
        "hire_date": fake.date_between(start_date="-10y", end_date="today")
    })
    
    import csv, os

outdir = r"C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\data"
os.makedirs(outdir, exist_ok=True)

with open(os.path.join(outdir, "clean_salespeople.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=salespeople[0].keys())
    writer.writeheader()
    writer.writerows(salespeople)

print(f"Generated {len(salespeople)} salespeople covering {len(countries)} countries")

import pandas as pd
import os

# Paths
outdir = r"C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\data"
salespeople_file = os.path.join(outdir, "clean_salespeople.csv")
territories_file = os.path.join(outdir, "clean_salesperson_territories.csv")

# Load the wide-format salespeople file
df_salespeople = pd.read_csv(salespeople_file)

# Split the comma-separated territories into long format
rows = []
for _, row in df_salespeople.iterrows():
    territories = str(row['territories']).split(", ")
    for t in territories:
        rows.append({
            "salesperson_id": row['salesperson_id'],
            "first_name": row['first_name'],
            "last_name": row['last_name'],
            "territory": t
        })

df_long = pd.DataFrame(rows)

# Save to CSV
df_long.to_csv(territories_file, index=False)

print(f"Created long-format file with {len(df_long)} rows → {territories_file}")