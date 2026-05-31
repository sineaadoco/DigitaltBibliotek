import sqlite3
from datetime import datetime

class Book:
    def __init__(self, title, author, isbn, available=1):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

def init_db():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    
    # Skapa tabeller
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        p_num TEXT UNIQUE,
        age INTEGER)''')
        
    cursor.execute('''CREATE TABLE IF NOT EXISTS books (
        isbn TEXT PRIMARY KEY,
        title TEXT,
        author TEXT,
        available INTEGER)''')
        
    cursor.execute('''CREATE TABLE IF NOT EXISTS loans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        book_isbn TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id),
        FOREIGN KEY(book_isbn) REFERENCES books(isbn))''')
        
    # Lägg till 5 startböcker om de inte finns
    books = [
        ('9789174291231', 'Utvandrarna', 'Vilhelm Moberg', 1),
        ('9789170377440', 'Män som hatar kvinnor', 'Stieg Larsson', 1),
        ('9789113092244', 'Kallocain', 'Karin Boye', 1),
        ('9789174292214', 'Bröderna Lejonhjärta', 'Astrid Lindgren', 1),
        ('9789100181211', 'Låt den rätte komma in', 'John Ajvide Lindqvist', 1)
    ]
    cursor.executemany('INSERT OR IGNORE INTO books VALUES (?, ?, ?, ?)', books)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
