import os
from faker import Faker
import csv
import random

fake = Faker()

# --- Parameters ---
NUM_CUSTOMERS = 5000
NUM_SUPPLIERS = 100
NUM_PRODUCTS = 1000
NUM_ORDERS = 100000
MAX_ORDER_LINES = 5

# target folder
outdir = r"C:\Users\leonw\OneDrive\Desktop\Projects\sql_faker_data\data"
os.makedirs(outdir, exist_ok=True)

# --- Customers ---
with open(os.path.join(outdir, "clean_customers.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["customer_id", "first_name", "last_name", "email", "city", "country"])
    for cid in range(1, NUM_CUSTOMERS + 1):
        writer.writerow([cid, fake.first_name(), fake.last_name(),
                         fake.email(), fake.city(), fake.country()])

# --- Suppliers ---
with open(os.path.join(outdir, "clean_suppliers.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["supplier_id", "supplier_name", "contact_name", "city", "country"])
    for sid in range(1, NUM_SUPPLIERS + 1):
        writer.writerow([sid, fake.company(), fake.name(), fake.city(), fake.country()])

# --- Products ---
categories = ["Grocery", "Beverage", "Electronics", "Clothing", "Books", "Sports", "Home"]
with open(os.path.join(outdir, "clean_products.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name", "category", "unit_price", "supplier_id"])
    for pid in range(1, NUM_PRODUCTS + 1):
        writer.writerow([pid, fake.word().capitalize(),
                         random.choice(categories),
                         round(random.uniform(2, 500), 2),
                         random.randint(1, NUM_SUPPLIERS)])

# --- Orders ---
with open(os.path.join(outdir, "clean_orders.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "customer_id", "order_date", "status"])
    for oid in range(1001, 1001 + NUM_ORDERS):
        cid = random.randint(1, NUM_CUSTOMERS)
        date = fake.date_between(start_date="-2y", end_date="today")
        status = random.choice(["Pending", "Shipped", "Cancelled"])
        writer.writerow([oid, cid, date, status])

# --- Order_Details ---
with open(os.path.join(outdir, "clean_order_details.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "product_id", "quantity", "unit_price"])
    for oid in range(1001, 1001 + NUM_ORDERS):
        for _ in range(random.randint(1, MAX_ORDER_LINES)):
            pid = random.randint(1, NUM_PRODUCTS)
            qty = random.randint(1, 10)
            price = round(random.uniform(2, 500), 2)
            writer.writerow([oid, pid, qty, price])