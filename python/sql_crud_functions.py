def insert(cursor):
    i_name = input("Enter name: ")
    i_salary = int(input("Enter salary: "))
    query = "INSERT INTO employees (name, salary) VALUES (%s, %s)"
    cursor.execute(query, (i_name, i_salary))
    print("Record inserted successfully ✅")

def read(cursor):
    query = "SELECT * FROM employees limit 3"
    cursor.execute(query)
    for row in cursor:
        print(row)
def update(cursor):
    query = "UPDATE employees SET salary = %s WHERE id = %s"
    i_id = input("Enter id:")
    i_salary =input("Enter salary:")
    cursor.execute(query, (i_salary,i_id))
    print("Record updated successfully ✅")
def delete(cursor):
    query = "DELETE FROM employees WHERE id = %s"
    i_id = input("Enter id:")
    cursor.execute(query, i_id)
