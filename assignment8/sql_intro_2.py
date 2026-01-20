import pandas as pd
import sqlite3

with sqlite3.connect("../db/lesson.db") as conn:
    # sql_statement = """SELECT c.customer_name, o.order_id, p.product_name FROM customers c JOIN orders o ON c.customer_id = o.customer_id 
    #  JOIN line_items li ON o.order_id = li.order_id LEFT JOIN products p ON li.product_id = p.product_id;"""
    # df = pd.read_sql_query(sql_statement, conn)
    # print(df.head(5))
    sql_statement = """SELECT c.customer_name, o.order_id, p.product_name, p.product_id, p.price, li.line_item_id, li.quantity  FROM customers c JOIN orders o ON c.customer_id = o.customer_id 
     JOIN line_items li ON o.order_id = li.order_id JOIN products p ON li.product_id = p.product_id;"""
    df = pd.read_sql_query(sql_statement, conn)

df["total"]= df['quantity'] * df['price']
print(df.head(5))

gb=df.groupby("product_id").agg({'line_item_id': 'count', 'total':'sum', 'product_name':'first'})

print(gb.head(5))

#add code for sorting DF by product name
order_summary.csv

