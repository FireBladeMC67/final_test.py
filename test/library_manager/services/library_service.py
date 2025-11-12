from db.connection import get_connection
from db import queries

def add_author(name, email, bio):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO authors (name, email, bio) VALUES (?, ?, ?)", (name, email, bio))
    conn.commit()
    conn.close()

def list_authors():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM authors")
    authors = cursor.fetchall()
    conn.close()
    return authors
