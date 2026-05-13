# Name:
#       Emilio Santa
# Assignment:
#       SQL and Python
# Reflection:
#       1. The part I liked most about this assignment was how applicable it was to a project I have been working on at my internship.
#       2. The part I struggled with the most was actually pretty funny; I was keep trying to run my code without having created the files in my laptop.
#       3. A decorator basically lets you add extra actions to a function without changing the function’s code and it is helpful coders reuse the same extra code on many functions.
#       4. SQL Select Joins works in my code by linking all three tables together into one result.
# Things Learned:
#       1. I learned how to create a SQLite database in Python and use SQL statements to create tables, insert data from text files, and query it all back out.
#       2. I learned how SQL joins let you combine data from multiple tables into one result set with a single query.

import sqlite3
import csv
import os



SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME    = os.path.join(SCRIPT_DIR, "retirement.db")



# Data Creation, Import, and Insertion

def create_tables(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Employee (
            EmployeeID INTEGER PRIMARY KEY,
            Name       TEXT    NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Pay (
            EmployeeID INTEGER NOT NULL,
            Year       INTEGER NOT NULL,
            Earnings   REAL    NOT NULL,
            PRIMARY KEY (EmployeeID, Year),
            FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS SocialSecurityMin (
            Year    INTEGER PRIMARY KEY,
            Minimum REAL    NOT NULL
        )
    """)


def table_is_empty(cursor, table_name):
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    return cursor.fetchone()[0] == 0


def load_employees(cursor, filepath=None):
    if filepath is None:
        filepath = os.path.join(SCRIPT_DIR, "Employee.txt")
    if not table_is_empty(cursor, "Employee"):
        return

    with open(filepath, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = [(int(r["EmployeeID"]), r["Name"].strip()) for r in reader]

    cursor.executemany(
        "INSERT INTO Employee (EmployeeID, Name) VALUES (?, ?)", rows
    )


def load_pay(cursor, filepath=None):
    if filepath is None:
        filepath = os.path.join(SCRIPT_DIR, "Pay.txt")
    if not table_is_empty(cursor, "Pay"):
        return

    with open(filepath, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = [
            (int(r["EmployeeID"]), int(r["Year"]), float(r["Earnings"]))
            for r in reader
        ]

    cursor.executemany(
        "INSERT INTO Pay (EmployeeID, Year, Earnings) VALUES (?, ?, ?)", rows
    )


def load_social_security_min(cursor, filepath=None):
    if filepath is None:
        filepath = os.path.join(SCRIPT_DIR, "SocialSecurityMinimum.txt")
    if not table_is_empty(cursor, "SocialSecurityMin"):
        return

    with open(filepath, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = [(int(r["Year"]), float(r["Minimum"])) for r in reader]

    cursor.executemany(
        "INSERT INTO SocialSecurityMin (Year, Minimum) VALUES (?, ?)", rows
    )


# Data Reporting

def print_retirement_report(cursor):

    query = """
        SELECT
            e.EmployeeID,
            e.Name,
            p.Year,
            p.Earnings,
            s.Minimum
        FROM Employee          AS e
        JOIN Pay               AS p ON e.EmployeeID = p.EmployeeID
        JOIN SocialSecurityMin AS s ON p.Year        = s.Year
        ORDER BY e.Name, p.Year ASC
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    print(f"{'Employee Name':<16} {'Year':<6} {'Earnings':>12}  {'Minimum':>12} {'Include'}")

    for emp_id, name, year, earnings, minimum in rows:
        qualifies = "Yes" if earnings >= minimum else "No"
        print(
            f"{name:<16} {year:<6} "
            f"{earnings:>12,.2f}  {minimum:>12,.2f} {qualifies}"
        )



# Main function

def main():
    conn   = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    create_tables(cursor)

    load_employees(cursor)
    load_pay(cursor)
    load_social_security_min(cursor)

    conn.commit()

    print_retirement_report(cursor)

    conn.close()


if __name__ == "__main__":
    main()
