import sqlite3

def create_database():
    connection = sqlite3.connect("database/employees.db")

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        department TEXT,
        salary REAL
    )
    """)

    connection.commit()
    connection.close()

    print("Database and Employee table created successfully!")

if __name__ == "__main__":
    create_database()