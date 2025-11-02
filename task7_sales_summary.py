# TASK 7 - Basic Sales Summary using SQLite in Python

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create or connect to SQLite database
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# 2. Create a sample sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# 3. Insert some dummy data
cursor.execute("DELETE FROM sales")  # clear previous data
sales_data = [
    ('Laptop', 5, 50000),
    ('Mouse', 20, 500),
    ('Keyboard', 10, 1500),
    ('Monitor', 7, 12000),
    ('Headphones', 15, 2000)
]
cursor.executemany("INSERT INTO sales VALUES (?, ?, ?)", sales_data)
conn.commit()

# 4. Run SQL query to get total quantity and revenue
query = """
SELECT product, 
       SUM(quantity) AS total_qty, 
       SUM(quantity * price) AS revenue 
FROM sales 
GROUP BY product
"""
df = pd.read_sql_query(query, conn)

# 5. Display the output
print("Basic Sales Summary:")
print(df)

# 6. Create a bar chart
plt.figure(figsize=(8,5))
plt.bar(df['product'], df['revenue'], color='skyblue')
plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("sales_chart.png")  # save chart
plt.show()

# Close connection
conn.close()
