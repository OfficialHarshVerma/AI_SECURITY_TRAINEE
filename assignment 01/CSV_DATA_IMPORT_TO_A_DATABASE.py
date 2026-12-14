import csv
import sqlite3

# creating the database needed
connection = sqlite3.connect("users.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS users(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Name VARCHAR(200),
        email VARCHAR(100) UNIQUE
    )
""")

connection.commit()

# reading and storing the csv
with open("users.csv","r",newline="",encoding="utf-8") as file:
    data = csv.DictReader(file)
    
    for user in data:
        connection.execute("""
            INSERT OR IGNORE INTO users(Name,email)
            VALUES (?,?)
        """,(user["name"],user['email']))

connection.commit()

# retrieving the stored csv inputs
retrieved = connection.execute("""
    SELECT * FROM users
    """).fetchall()

print(retrieved)

# python CSV_DATA_IMPORT_TO_A_DATABASE.py