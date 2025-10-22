
# 📊 Faker Data Project

## Overview
I built this project to demonstrate an end‑to‑end workflow: generating **synthetic data in Python**, loading it into **SQL Server**, and running **SQL analysis** to extract business insights. The aim is to showcase my technical skills in data generation, database design, and analytical storytelling.

---

## 🔧 What I Did
- **Data Generation (Python)**
  - Used the `Faker` library to create realistic synthetic sales data (customers, products, orders, order details).
  - Exported the data into CSVs for import into SQL Server.

- **Database Setup (SQL Server / SSMS)**
  - Designed a clean relational schema with primary/foreign keys and constraints.
  - Imported the synthetic data into SQL Server tables.
  - Troubleshot schema alignment and referential integrity issues.

- **SQL Analysis**
  - Wrote queries to calculate revenue, cost, and profit by year.
  - Explored sales trends by salesperson, customer, and supplier.
  - Focused on queries that balance ad‑hoc analysis with reusable reporting.

- **Version Control (GitHub)**
  - Organised the repo into clear folders for scripts, SQL, data, and outputs.
  - Added a `.gitignore` to exclude heavy database files (`.mdf`, `.ldf`) and environment folders (`.venv`).
  - Pushed the project to GitHub for sharing and portfolio use.

---

## 📂 Project Structure
```
sql_faker_data/
│
├── data/                  # Raw/generated datasets
├── faker_scripts_python/  # Python scripts for data generation
├── outputs/               # Analysis outputs (CSV, charts, etc.)
├── sql_scripts/           # SQL queries for schema + analysis
├── clean_faker.ipynb      # Jupyter notebook (data cleaning + workflow)
├── .gitignore             # Ignore DB + environment files
└── README.md              # Project documentation
```

---

## 🚀 How to Use
1. Clone the repo:
   ```bash
   git clone https://github.com/Leonw98/faker_data.git
   ```
2. Run the Python scripts in `faker_scripts_python/` to generate synthetic data.  
3. Import the CSVs into SQL Server using the schema in `sql_scripts/`.  
4. Run the analysis queries to explore revenue, cost, and profit trends.  
5. Open the Jupyter notebook to see the workflow documented step by step:  
   👉 [clean_faker.ipynb](https://github.com/Leonw98/faker_data/blob/main/clean_faker.ipyng.ipynb)

---

## 💡 Why This Matters
This project demonstrates:
- My ability to **design and manage relational databases**.  
- My skill in **writing SQL for business analysis**.  
- My workflow for **building reproducible, well‑documented pipelines**.  
- How I can turn **synthetic data** into meaningful insights and narratives.

---

## 🔮 Next Steps
- Expand the dataset with more business dimensions (territories, promotions, returns).  
- Build **Power BI dashboards** on top of the SQL queries.  
- Automate the pipeline end‑to‑end with Python scripts and scheduled jobs.  


