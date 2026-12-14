import requests
import sqlite3


# SQLite database and table creation
connection = sqlite3.connect("books.db")

connection.execute("""

    CREATE TABLE IF NOT EXISTS books(

        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Book_key VARCHAR(100) UNIQUE,
        Title VARCHAR(100),
        Author VARCHAR(100),
        Publish_year INTEGER,
        Category VARCHAR(400)

    )
""")

connection.commit()


# user input
user = input("Enter the book you want: ")

api_url = f"https://openlibrary.org/search.json?q={user}&limit=20"

response = requests.get(api_url,timeout=12)
response.raise_for_status()
data = response.json()

# retriving and storing the data
for book in data["docs"]:
    Book_key = book.get("key")
    Title = book.get("title","unknown")
    Authors = book.get("author_name",["unknown"])
    Publish_year = book.get("first_publish_year")
    Category = book.get("subject",["unknown"])

    connection.execute("""
        INSERT OR IGNORE INTO books(Book_key, Title, Author, Publish_year, Category)
        VALUES (?,?,?,?,?)
    """,(Book_key, Title, ",".join(Authors), Publish_year, ",".join(Category))
    )

connection.commit()


# retriever from the database and printing it.
books = connection.execute("""
    SELECT * FROM books
""").fetchall()

for book in books:
    print(book)

connection.close()


# python API_DATA_RETRIEVAL_AND_STORAGE.py