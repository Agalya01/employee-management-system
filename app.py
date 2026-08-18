import sqlite3

connection = sqlite3.connect("employees.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        department TEXT NOT NULL,
        salary REAL NOT NULL
    )
""")

# Get employee details
name = input("Enter employee name: ")
email = input("Enter employee email: ")
department = input("Enter department: ")
salary = float(input("Enter salary: "))

# SAVE employee into database
cursor.execute("""
    INSERT INTO employees
    (name, email, department, salary)
    VALUES (?, ?, ?, ?)
""", (name, email, department, salary))

connection.commit()

print("Employee added successfully!")

# READ employees from database
cursor.execute("SELECT * FROM employees")

employees = cursor.fetchall()

print("\nEmployee List:")

for employee in employees:
    print(employee)

# SEARCH employee
keyword = input("\nEnter employee name to search: ")

cursor.execute("""
    SELECT * FROM employees
    WHERE name LIKE ?
""", ('%' + keyword + '%',))

results = cursor.fetchall()

print("\nSearch Results:")

for employee in results:
    print(employee)

# UPDATE employee

employee_id = int(input("\nEnter employee ID to update: "))

new_salary = float(input("Enter new salary: "))

cursor.execute("""
    UPDATE employees
    SET salary = ?
    WHERE id = ?
""", (new_salary, employee_id))

connection.commit()

print("Employee updated successfully!")

# DELETE employee

employee_id = int(input("\nEnter employee ID to delete: "))

cursor.execute(
    "DELETE FROM employees WHERE id = ?",
    (employee_id,)
)

connection.commit()

print("Employee deleted successfully!")
connection.close()