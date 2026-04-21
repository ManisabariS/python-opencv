from sql_db_connection import *

def insert_user(cursor):
    print("Inserted")

def update_user(cursor):
    print("Updated")

def read_database(cursor):
    for row in cursor:
        print(row)


# connect_db(insert_user,
#            "INSERT INTO employees VALUES (36,'Ram',40000)")

connect_db(read_database,
           "SELECT * FROM employees")

# connect_db(
#     update_user,
#     "UPDATE employees SET salary = 80000 WHERE id = 35"
# )?