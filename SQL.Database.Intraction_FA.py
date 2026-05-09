# Name: Fahad Aljashaami
# Assignment: SQL and Python
# Reflection:
# I liked learning how to connect Python with a database and print the results.
# I struggled a little with the joins and getting the files connected correctly.
# DDL statements are used to create tables in a database.
# DML statements are used to insert data into the tables.
# SQL joins combine data from multiple tables using matching columns.
# 1. I learned how to use SQLite with Python.
# 2. I learned how to join tables together using SQL.

import sqlite3


# connect to database
conn = sqlite3.connect("SocialSecurity.db")

# create cursor
cur = conn.cursor()


# create Employee table
cur.execute("""
CREATE TABLE IF NOT EXISTS Employee
(
    EmployeeID INTEGER,
    Name TEXT
)
""")


# create Pay table
cur.execute("""
CREATE TABLE IF NOT EXISTS Pay
(
    EmployeeID INTEGER,
    Year INTEGER,
    Earnings REAL
)
""")


# create SocialSecurityMin table
cur.execute("""
CREATE TABLE IF NOT EXISTS SocialSecurityMin
(
    Year INTEGER,
    Minimum REAL
)
""")


# delete old data if program runs again
cur.execute("DELETE FROM Employee")
cur.execute("DELETE FROM Pay")
cur.execute("DELETE FROM SocialSecurityMin")


# open Employee.txt
employeeFile = open(r"C:\Users\fahad\Downloads\New folder (2)\Employee.txt", "r")

next(employeeFile)

for line in employeeFile:

    data = line.strip().split(",")

    empID = int(data[0])
    empName = data[1]

    cur.execute(
        "INSERT INTO Employee VALUES (?, ?)",
        (empID, empName)
    )

employeeFile.close()


# open Pay.txt
payFile = open(r"C:\Users\fahad\Downloads\New folder (2)\Pay.txt", "r")

next(payFile)

for line in payFile:

    data = line.strip().split(",")

    empID = int(data[0])
    year = int(data[1])
    earnings = float(data[2])

    cur.execute(
        "INSERT INTO Pay VALUES (?, ?, ?)",
        (empID, year, earnings)
    )

payFile.close()


# open SocialSecurityMinimum.txt
minFile = open(r"C:\Users\fahad\Downloads\New folder (2)\SocialSecurityMinimum.txt", "r")

next(minFile)

for line in minFile:

    data = line.strip().split(",")

    year = int(data[0])
    minimum = float(data[1])

    cur.execute(
        "INSERT INTO SocialSecurityMin VALUES (?, ?)",
        (year, minimum)
    )

minFile.close()


# save changes
conn.commit()


# join tables
sql = """
SELECT Employee.Name,
       Pay.Year,
       Pay.Earnings,
       SocialSecurityMin.Minimum
FROM Employee
JOIN Pay
ON Employee.EmployeeID = Pay.EmployeeID
JOIN SocialSecurityMin
ON Pay.Year = SocialSecurityMin.Year
ORDER BY Employee.Name, Pay.Year
"""

cur.execute(sql)

results = cur.fetchall()


# headings
print("Employee Name\t\tYear\tEarnings\tMinimum\tInclude")


# process rows
for row in results:

    name = row[0]
    year = row[1]
    earnings = row[2]
    minimum = row[3]

    if earnings >= minimum:
        include = "Yes"
    else:
        include = "No"

    print(f"{name:20} {year:<6} {earnings:>12,.2f} {minimum:>12,.2f} {include}")


