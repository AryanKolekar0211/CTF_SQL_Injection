import sqlite3
import os

DATABASE = "database.db"

# Delete old database if it exists
if os.path.exists(DATABASE):
    os.remove(DATABASE)

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL,
    department TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    status TEXT NOT NULL,
    flag TEXT NOT NULL
)
""")

# Sample employee records
employees = [

    (
        "admin",
        "admin123",
        "Administrator",
        "Cyber Security",
        "admin@gcs.local",
        "9876543210",
        "Active",
        "FLAG{SQLI_SUCCESS}"
    ),

    (
        "manager",
        "manager123",
        "Manager",
        "Operations",
        "manager@gcs.local",
        "9876543211",
        "Active",
        "FLAG{MANAGER_ACCESS}"
    ),

    (
        "employee1",
        "emp123",
        "Employee",
        "Development",
        "employee1@gcs.local",
        "9876543212",
        "Active",
        "FLAG{EMPLOYEE_ACCESS}"
    ),

    (
        "employee2",
        "emp456",
        "Employee",
        "Human Resources",
        "employee2@gcs.local",
        "9876543213",
        "Active",
        "FLAG{EMPLOYEE_2}"
    ),

    (
        "employee3",
        "emp789",
        "Employee",
        "Finance",
        "employee3@gcs.local",
        "9876543214",
        "Inactive",
        "FLAG{EMPLOYEE_3}"
    )
]

cursor.executemany("""
INSERT INTO users (
    username,
    password,
    role,
    department,
    email,
    phone,
    status,
    flag
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", employees)

conn.commit()
conn.close()

print("=" * 50)
print("Database created successfully!")
print("File: database.db")
print("Total Employees:", len(employees))
print("=" * 50)