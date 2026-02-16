import pandas as pd
import sqlite3
import os

# -------------------------
# FILE CHECK
# -------------------------
if not os.path.exists("students.csv"):
    print("students.csv file not found")
    exit()

if not os.path.exists("departments.csv"):
    print("departments.csv file not found")
    exit()

# -------------------------
# EXTRACT
# -------------------------
students = pd.read_csv("students.csv")
departments = pd.read_csv("departments.csv")

# -------------------------
# TRANSFORM
# -------------------------
students["average"] = students[["mark1", "mark2", "mark3"]].mean(axis=1)

# Filter pass students
students = students[students["average"] >= 50]

print("\nAfter Transformation:")
print(students)

# -------------------------
# LOAD TO SQL
# -------------------------
conn = sqlite3.connect("students.db")

students.to_sql("students", conn, if_exists="replace", index=False)
departments.to_sql("departments", conn, if_exists="replace", index=False)

# -------------------------
# SQL JOIN + ROUND
# -------------------------
query = """
SELECT s.id,
       s.name,
       d.dept_name,
       ROUND(s.average, 2) AS average
FROM students s
JOIN departments d
ON s.dept_id = d.dept_id
"""

result = pd.read_sql_query(query, conn)

# -------------------------
# FINAL LOAD
# -------------------------
result.to_csv("final_report.csv", index=False)

print("\nFinal Report:")
print(result)

conn.close()
