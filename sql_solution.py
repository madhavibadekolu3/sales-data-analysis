import sqlite3
import csv
from logger import logger

DB_PATH = "data/xyz_sales.db"
OUTPUT_FILE = "results_sql.csv"

logger.info("SQL ETL job started")

try:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    logger.info("Connected to SQLite database")

    query = """
                SELECT
                    c.customer_id AS Customer,
                    c.age AS Age,
                    i.item_name AS ItemName,
                    CAST(SUM(COALESCE(o.quantity, 0)) AS INT) AS Item_Quantity
                FROM sales s
                JOIN customers c ON s.customer_id = c.customer_id
                JOIN orders o ON s.sales_id = o.sales_id
                JOIN items i ON o.item_id = i.item_id
                WHERE c.age BETWEEN 18 AND 35
                GROUP BY c.customer_id, c.Age, i.item_name
                HAVING Item_Quantity > 0
                ORDER BY c.customer_id;
            """

    rows = cursor.execute(query).fetchall()
    logger.info("Query executed successfully. Rows fetched: %d", len(rows))

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["Customer", "Age", "Item", "Item_Quantity"])
        writer.writerows(rows)

    logger.info("CSV written successfully: %s (rows=%d)", OUTPUT_FILE, len(rows))

    conn.close()
    logger.info("Database connection closed")
    logger.info("SQL ETL job completed successfully")

except Exception:
    logger.exception("SQL ETL job failed")
    raise
