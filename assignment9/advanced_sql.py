import pandas as pd
import sqlite3
# def task_one():
#     with sqlite3.connect("../db/lesson.db") as conn:
#         cursor= conn.cursor()
#         # Instances where you should declare a select 
#             # You want it to display
#             #You need to give it an alias for a join
#             #you need it for some type of operation
#         query="""
#         SELECT o.order_id,
#             l.product_id AS product_id_l,
#             l.order_id AS order_id_l,
#             SUM(price) * l.quantity AS product_total
#         FROM orders AS o, line_items AS l, products AS p
#         JOIN line_items ON product_id_l = p.product_id JOIN line_items ON o.order_id= order_id_l
#         GROUP BY order_id_l
#         ORDER BY order_id_l
#         LIMIT 5
#         """
#         try:
#             cursor.execute(query)
#             total_price=cursor.fetchall()
#             for price in total_price:
#                 print(price[0])
#             conn.commit()
#         except sqlite3.Error as e:
#             print(f"An error occurred: {e}")
#         finally:
#             conn.close()
# task_one()

# def task_two():
#     with sqlite3.connect("../db/lesson.db") as conn:
#         cursor= conn.cursor()
#        #Find the average cost of each customers order
#         # relevant tables: customers, orders, tables
#         #This is NOT dry, ran into error with task one so I am unable to built off the results in previous task
#         query="""
#         SELECT o.order_id,
#             l.product_id AS product_id_l,
#             l.order_id AS order_id_l,
#             c.customer_id AS customer_id_c,
#             SUM(price) * l.quantity AS product_total
#         FROM orders AS o, line_items AS l, products AS p, customers AS c 
#         JOIN customers ON o.customer_id=customer_id_c
#         JOIN line_items ON product_id_l = p.product_id
#         JOIN line_items ON o.order_id= order_id_l
#         WHERE product_total=(
#             SELECT AVG(product_total)
#             FROM customers
#             WHERE o.customer_id=customer_id_c
#         )
#         GROUP BY customer_id
#         HAVING AVG(product_total)
#         """
#         # err above cause by not building on top of exisitng query
#             # needs to be a column for product total to be transformed from
#         try:
#             cursor.execute(query)
#             results=cursor.fetchall()
#             for price in results:
#                 print(price[0])
#             conn.commit()
#         except sqlite3.Error as e:
#             print(f"An error occurred: {e}")
#         finally:
#             # conn.close()
#             print('hey')

# task_two()

def task_four():
    with sqlite3.connect("../db/lesson.db") as conn:
        cursor= conn.cursor()
        # unsure what column to put inside count
        query="""
        SELECT o.order_id, 
            o.employee_id as employee_id_o,
            first_name, 
            last_name,
            COUNT(*) as order_count
        FROM orders AS o, employees
        JOIN orders ON employee_id_o=employee_id 
        GROUP BY employee.id
        HAVING COUNT(order_count)> 5
        """
        try:
            cursor.execute(query)
            total_price=cursor.fetchall()
            for price in total_price:
                print(price[0])
            conn.commit()
        except sqlite3.Error as e:
            print(f"An error occurred: {e}")
        # finally:
        #     conn.close()
task_four()

