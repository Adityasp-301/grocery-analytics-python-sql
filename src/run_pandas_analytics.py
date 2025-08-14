
"""Do extra analytics in pandas + matplotlib and save charts.
Usage: python src/run_pandas_analytics.py
"""
import os, sqlite3
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
OUT_DIR = os.path.join(BASE_DIR, "outputs")
DB_PATH = os.path.join(BASE_DIR, "ecom.db")

def fetch_table(conn, name):
    return pd.read_sql_query(f"SELECT * FROM {name}", conn)

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    customers = fetch_table(conn, "customers")
    products = fetch_table(conn, "products")
    orders = fetch_table(conn, "orders")
    order_items = fetch_table(conn, "order_items")
    conn.close()

    # Parse dates
    orders['order_datetime'] = pd.to_datetime(orders['order_datetime'])

    # Completed only
    completed = orders[orders['status'] == 'completed'][['order_id','order_datetime']].merge(
        order_items, on='order_id', how='left'
    )

    # Monthly revenue
    completed['year_month'] = completed['order_datetime'].dt.to_period('M').astype(str)
    monthly_rev = completed.groupby('year_month')['line_total'].sum().round(2).reset_index()
    monthly_rev.to_csv(os.path.join(OUT_DIR, "monthly_revenue.csv"), index=False)

    # Plot monthly revenue
    plt.figure()
    plt.plot(monthly_rev['year_month'], monthly_rev['line_total'])
    plt.xticks(rotation=45, ha='right')
    plt.title('Monthly Revenue')
    plt.xlabel('Year-Month')
    plt.ylabel('Revenue')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "monthly_revenue.png"))
    plt.close()

    # Category revenue
    cat = completed.merge(products[['product_id','category']], on='product_id', how='left')
    cat_rev = cat.groupby(['year_month','category'])['line_total'].sum().round(2).reset_index()
    cat_rev.to_csv(os.path.join(OUT_DIR, "category_revenue_by_month.csv"), index=False)

    # Top products by revenue
    top_prod = cat.groupby(['product_id'])['line_total'].sum().sort_values(ascending=False).head(10).reset_index()
    top_prod = top_prod.merge(products[['product_id','product_name','category']], on='product_id', how='left')
    top_prod.to_csv(os.path.join(OUT_DIR, "top10_products.csv"), index=False)

    # Plot top products bar
    plt.figure()
    plt.bar(top_prod['product_name'], top_prod['line_total'])
    plt.xticks(rotation=45, ha='right')
    plt.title('Top 10 Products by Revenue')
    plt.xlabel('Product')
    plt.ylabel('Revenue')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "top10_products.png"))
    plt.close()

    # RFM (Recency, Frequency, Monetary)
    max_date = orders['order_datetime'].max()
    completed_orders = completed.groupby('order_id')['line_total'].sum().reset_index()
    ord_cust = orders[['order_id','customer_id','order_datetime','status']].merge(
        completed_orders, on='order_id', how='left'
    )
    ord_cust = ord_cust[ord_cust['status'] == 'completed']

    rfm = ord_cust.groupby('customer_id').agg(
        recency_days = ('order_datetime', lambda s: (max_date - s.max()).days),
        frequency = ('order_id', 'nunique'),
        monetary = ('line_total','sum')
    ).reset_index()

    # Score (simple quantile-based)
    rfm['R_score'] = pd.qcut(-rfm['recency_days'], 5, labels=[1,2,3,4,5])  # lower recency_days -> better
    rfm['F_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
    rfm['M_score'] = pd.qcut(rfm['monetary'].rank(method='first'), 5, labels=[1,2,3,4,5])
    rfm['RFM_score'] = rfm['R_score'].astype(int) + rfm['F_score'].astype(int) + rfm['M_score'].astype(int)
    rfm.to_csv(os.path.join(OUT_DIR, "rfm_scores.csv"), index=False)

    # Plot frequency distribution
    plt.figure()
    rfm['frequency'].hist(bins=20)
    plt.title('Order Frequency Distribution')
    plt.xlabel('Orders per Customer')
    plt.ylabel('Customers')
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "frequency_distribution.png"))
    plt.close()

    # Cohort analysis (by signup month vs order month)
    customers['signup_date'] = pd.to_datetime(customers['signup_date'])
    orders['order_month'] = orders['order_datetime'].dt.to_period('M').astype(str)
    customers['signup_month'] = customers['signup_date'].dt.to_period('M').astype(str)
    cust_orders = orders[orders['status']=='completed'][['order_id','customer_id','order_month']].merge(
        customers[['customer_id','signup_month']], on='customer_id', how='left'
    )
    cohort = cust_orders.groupby(['signup_month','order_month']).size().unstack(fill_value=0)
    cohort.to_csv(os.path.join(OUT_DIR, "cohort_counts.csv"))

    # Simple cohort heatmap
    plt.figure()
    plt.imshow(cohort.values, aspect='auto')
    plt.title('Cohort Order Counts (Signup Month x Order Month)')
    plt.xlabel('Order Month')
    plt.ylabel('Signup Month')
    plt.xticks(range(len(cohort.columns)), cohort.columns, rotation=45, ha='right')
    plt.yticks(range(len(cohort.index)), cohort.index)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "cohort_heatmap.png"))
    plt.close()

    print("Analytics completed. Outputs saved to:", OUT_DIR)

if __name__ == "__main__":
    main()
