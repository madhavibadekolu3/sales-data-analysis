import sqlite3
import pandas as pd
from logger import logger

DB_PATH = "data/xyz_sales.db"
OUTPUT_FILE = "results_pandas.csv"

logger.info("Pandas ETL job started")

try:
    conn = sqlite3.connect(DB_PATH)
    logger.info("Connected to SQLite database")
    query = """ SELECT c.customer_id AS Customer, 
                c.age AS Age,
                i.item_name AS Item, 
                o.quantity AS Quantity 
                FROM sales s 
                JOIN customers c ON s.customer_id = c.customer_id 
                JOIN orders o ON s.sales_id = o.sales_id 
                JOIN items i ON o.item_id = i.item_id 
                WHERE c.age BETWEEN 18 AND 35 """

    df = pd.read_sql(query, conn)
    conn.close()
    logger.info("Fetched %d rows from database", len(df))

    # Replace NULL quantities with 0
    df["Quantity"] = df["Quantity"].fillna(0)

    # Aggregate
    result = (
        df.groupby(["Customer", "Age", "Item"], as_index=False)["Quantity"]
          .sum()
    )

    # Remove zero quantities
    result = result[result["Quantity"] > 0]

    # Convert to int (no decimals)
    result["Quantity"] = result["Quantity"].astype(int)

    result.to_csv(OUTPUT_FILE, sep=";", index=False)
    logger.info("CSV written successfully: %s (rows=%d)", OUTPUT_FILE, len(result))

    logger.info("Pandas ETL job completed successfully")

except Exception:
    logger.exception("Pandas ETL job failed")
    raise
