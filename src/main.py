from employee import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee
)

while True:

    print("\n" + "=" * 40)
    print("EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    # ---------------- ADD EMPLOYEE ----------------
    if choice == "1":

        # Name Validation
        while True:
            name = input("Enter Name: ").strip()
            if name == "":
                print("Name cannot be empty!")
            else:
                break

        # Age Validation
        while True:
            try:
                age = int(input("Enter Age: "))
                if age <= 0:
                    print("Age must be greater than 0.")
                else:
                    break
            except ValueError:
                print("Please enter a valid age.")

        # Department Validation
        while True:
            department = input("Enter Department: ").strip()
            if department == "":
                print("Department cannot be empty!")
            else:
                break

        # Salary Validation
        while True:
            try:
                salary = float(input("Enter Salary: "))
                if salary < 0:
                    print("Salary cannot be negative.")
                else:
                    break
            except ValueError:
                print("Please enter a valid salary.")

        add_employee(name, age, department, salary)

    # ---------------- VIEW ----------------
    elif choice == "2":

        view_employees()

    # ---------------- SEARCH ----------------
    elif choice == "3":

        while True:
            try:
                employee_id = int(input("Enter Employee ID: "))
                break
            except ValueError:
                print("Please enter a valid Employee ID.")

        search_employee(employee_id)

    # ---------------- UPDATE ----------------
    elif choice == "4":

        while True:
            try:
                employee_id = int(input("Enter Employee ID: "))
                break
            except ValueError:
                print("Please enter a valid Employee ID.")

        while True:
            name = input("Enter New Name: ").strip()
            if name == "":
                print("Name cannot be empty!")
            else:
                break

        while True:
            try:
                age = int(input("Enter New Age: "))
                if age <= 0:
                    print("Age must be greater than 0.")
                else:
                    break
            except ValueError:
                print("Please enter a valid age.")

        while True:
            department = input("Enter New Department: ").strip()
            if department == "":
                print("Department cannot be empty!")
            else:
                break

        while True:
            try:
                salary = float(input("Enter New Salary: "))
                if salary < 0:
                    print("Salary cannot be negative.")
                else:
                    break
            except ValueError:
                print("Please enter a valid salary.")

        update_employee(employee_id, name, age, department, salary)

    # ---------------- DELETE ----------------
    elif choice == "5":

        while True:
            try:
                employee_id = int(input("Enter Employee ID: "))
                break
            except ValueError:
                print("Please enter a valid Employee ID.")

        confirm = input("Are you sure you want to delete this employee? (Y/N): ")

        if confirm.lower() == "y":
            delete_employee(employee_id)
        else:
            print("Delete operation cancelled.")

    # ---------------- EXIT ----------------
    elif choice == "6":

        print("\nThank You for using Employee Management System!")
        break

    # ---------------- INVALID ----------------
    else:

        print("Invalid Choice! Please select a valid option.")