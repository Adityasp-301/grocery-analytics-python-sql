# Grocery Store Sales & Customer Analytics (Python + SQL + VS Code)

A complete beginner-friendly project that combines **Python**, **SQL (SQLite)**, and **data analytics**.
You will load CSV datasets into a SQLite database, run SQL analyses, and build Python analytics & charts.

## What you'll learn
- Create a relational schema and load data (ETL)
- Write SQL for KPIs (Monthly Revenue, Top Products, AOV, New vs Returning)
- Use Python (pandas + matplotlib) for RFM and cohort analysis
- Save charts and tables as files

## Project structure
```
ecommerce_analytics/
  data/
    customers.csv
    products.csv
    orders.csv
    order_items.csv
  sql/
    schema.sql
    analysis.sql
  src/
    setup_db.py
    run_sql_analytics.py
    run_pandas_analytics.py
  outputs/   # generated
  ecom.db    # generated
```
## Step-by-step (VS Code)

1. **Install**
   - Python 3.10+
   - VS Code + "Python" extension

2. **Open the project**
   - Unzip the folder and open it in VS Code (`File > Open Folder...`).

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv .venv
   # Activate
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install pandas matplotlib
   ```
   (SQLite is built-in with Python: `sqlite3`)

5. **Create the database and load data**
   ```bash
   python src/setup_db.py
   ```
   This creates `ecom.db` and loads all four CSVs.

6. **Run the SQL analytics**
   ```bash
   python src/run_sql_analytics.py
   ```
   Look at `outputs/sql_result_*.csv` for results:
   - Monthly revenue
   - Top 10 products
   - New vs Returning customers per month
   - AOV per month
   - Category performance by month

7. **Run the Python analytics & charts**
   ```bash
   python src/run_pandas_analytics.py
   ```
   Check `outputs/` for:
   - `monthly_revenue.png`
   - `top10_products.png`
   - `frequency_distribution.png`
   - `cohort_heatmap.png`
   - CSVs with detailed tables (RFM, category revenue, etc.)

8. **Edit, explore, extend**
   - Try new queries in `sql/analysis.sql`
   - Build your own charts in `src/run_pandas_analytics.py`
   - Connect this SQLite DB to Power BI or a dashboard if you want!

## Tips
- If you get an import error in VS Code, ensure your interpreter is set to the venv (`Ctrl/Cmd+Shift+P > Python: Select Interpreter`).
- To inspect tables quickly:
  ```sql
  SELECT * FROM orders LIMIT 5;
  ```
- To reset the project: delete `ecom.db` and the `outputs/` folder, then re-run the scripts.

Happy analyzing!
