import sqlite3


class EmployeeManagementSystem:

    def __init__(self):
        self.connection = sqlite3.connect("employees.db")
        self.cursor = self.connection.cursor()

        self.create_table()

    # ---------------- CREATE TABLE ----------------

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)

        self.connection.commit()

    # ---------------- ADD EMPLOYEE ----------------

    def add_employee(self):

        print("\n--- Add Employee ---")

        name = input("Enter employee name: ")
        email = input("Enter employee email: ")
        department = input("Enter department: ")

        # Handle invalid salary
        try:
            salary = float(input("Enter salary: "))

        except ValueError:
            print("Invalid salary! Please enter a number.")
            return

        # Handle duplicate email
        try:

            self.cursor.execute("""
                INSERT INTO employees
                (name, email, department, salary)
                VALUES (?, ?, ?, ?)
            """, (name, email, department, salary))

            self.connection.commit()

            print("Employee added successfully!")

        except sqlite3.IntegrityError:
            print("Email already exists! Please use a different email.")

    # ---------------- VIEW EMPLOYEES ----------------

    def view_employees(self):

        print("\n" + "=" * 80)
        print("                         EMPLOYEE LIST")
        print("=" * 80)

        self.cursor.execute("SELECT * FROM employees")

        employees = self.cursor.fetchall()

        if not employees:
            print("No employees found!")
            print("=" * 80)
            return

        print(
            f"{'ID':<5}"
            f"{'Name':<15}"
            f"{'Email':<28}"
            f"{'Department':<15}"
            f"{'Salary':>10}"
        )

        print("-" * 80)

        for employee in employees:
            print(
                f"{employee[0]:<5}"
                f"{employee[1]:<15}"
                f"{employee[2]:<28}"
                f"{employee[3]:<15}"
                f"{employee[4]:>10.2f}"
            )

        print("=" * 80)

    # ---------------- SEARCH EMPLOYEE ----------------

    def search_employee(self):

        print("\n--- Search Employee ---")

        keyword = input("Enter employee name to search: ")

        self.cursor.execute("""
            SELECT * FROM employees
            WHERE name LIKE ?
        """, ('%' + keyword + '%',))

        results = self.cursor.fetchall()

        if not results:
            print("No employee found!")
            return

        print(
            f"\n{'ID':<5}"
            f"{'Name':<15}"
            f"{'Email':<28}"
            f"{'Department':<15}"
            f"{'Salary':>10}"
        )

        print("-" * 80)

        for employee in results:
            print(
                f"{employee[0]:<5}"
                f"{employee[1]:<15}"
                f"{employee[2]:<28}"
                f"{employee[3]:<15}"
                f"{employee[4]:>10.2f}"
            )

    # ---------------- UPDATE EMPLOYEE ----------------

    def update_employee(self):

        print("\n--- Update Employee ---")

        try:
            employee_id = int(
                input("Enter employee ID to update: ")
            )

            new_salary = float(
                input("Enter new salary: ")
            )

        except ValueError:
            print("Invalid ID or salary! Please enter valid numbers.")
            return

        self.cursor.execute("""
            UPDATE employees
            SET salary = ?
            WHERE id = ?
        """, (new_salary, employee_id))

        if self.cursor.rowcount == 0:

            print("Employee not found!")

        else:

            self.connection.commit()

            print("Employee updated successfully!")

    # ---------------- DELETE EMPLOYEE ----------------

    def delete_employee(self):

        print("\n--- Delete Employee ---")

        try:
            employee_id = int(
                input("Enter employee ID to delete: ")
            )

        except ValueError:

            print("Invalid employee ID! Please enter a number.")
            return

        self.cursor.execute(
            "DELETE FROM employees WHERE id = ?",
            (employee_id,)
        )

        if self.cursor.rowcount == 0:

            print("Employee not found!")

        else:

            self.connection.commit()

            print("Employee deleted successfully!")

    # ---------------- MAIN MENU ----------------

    def run(self):

        while True:

            print("\n================================")
            print("   EMPLOYEE MANAGEMENT SYSTEM")
            print("================================")

            print("1. Add Employee")
            print("2. View Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":

                self.add_employee()

            elif choice == "2":

                self.view_employees()

            elif choice == "3":

                self.search_employee()

            elif choice == "4":

                self.update_employee()

            elif choice == "5":

                self.delete_employee()

            elif choice == "6":

                print("Thank you!")
                break

            else:

                print("Invalid choice! Please select 1-6.")


# ---------------- START APPLICATION ----------------

system = EmployeeManagementSystem()

system.run()

system.connection.close()