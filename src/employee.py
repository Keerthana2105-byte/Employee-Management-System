import sqlite3

DATABASE = "database/employees.db"


# ---------------- ADD EMPLOYEE ----------------

def add_employee(name, age, department, salary):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO employees(name, age, department, salary)
        VALUES (?, ?, ?, ?)
    """, (name, age, department, salary))

    connection.commit()
    connection.close()


# ---------------- VIEW EMPLOYEES ----------------

def view_employees():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM employees
    """)

    employees = cursor.fetchall()

    connection.close()

    return employees


# ---------------- SEARCH EMPLOYEE ----------------

def search_employee(keyword):

    connection = sqlite3.connect("database/employees.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM employees
        WHERE name LIKE ?
    """, ('%' + keyword + '%',))

    rows = cursor.fetchall()

    connection.close()

    return rows


# ---------------- UPDATE EMPLOYEE ----------------

def update_employee(employee_id, name, age, department, salary):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE employees
        SET
            name = ?,
            age = ?,
            department = ?,
            salary = ?
        WHERE employee_id = ?
    """, (name, age, department, salary, employee_id))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated


# ---------------- DELETE EMPLOYEE ----------------

def delete_employee(employee_id):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM employees
        WHERE employee_id = ?
    """, (employee_id,))

    connection.commit()

    deleted = cursor.rowcount

    connection.close()

    return deleted