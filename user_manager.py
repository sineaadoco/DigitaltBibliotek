import os
import sys
import sqlite3
from datetime import date

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import init_db

def register_user(first_name, last_name, birthdate):
    year = int(birthdate[:4])
    month = int(birthdate[4:6])
    day = int(birthdate[6:8])
    today = date.today()
    age = today.year - year - ((today.month, today.day) < (month, day))
    p_num = birthdate
    return {
        'first_name': first_name,
        'last_name': last_name,
        'p_num': p_num,
        'age': age
    }

def get_db():
    return sqlite3.connect('library.db')

def show_available_books():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT isbn, title, author FROM books WHERE available = 1")
    books = cursor.fetchall()
    conn.close()
    return books

def loan_book(user_id, book_isbn):
    conn = get_db()
    cursor = conn.cursor()
    # Kontrollera om boken är ledig
    cursor.execute("SELECT available FROM books WHERE isbn = ?", (book_isbn,))
    res = cursor.fetchone()
    if res and res[0] == 1:
        cursor.execute("INSERT INTO loans (user_id, book_isbn) VALUES (?, ?)", (user_id, book_isbn))
        cursor.execute("UPDATE books SET available = 0 WHERE isbn = ?", (book_isbn,))
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False

def show_user_loans(user_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''SELECT books.title, books.author FROM loans 
                      JOIN books ON loans.book_isbn = books.isbn 
                      WHERE loans.user_id = ?''', (user_id,))
    loans = cursor.fetchall()
    conn.close()
    return loans

def show_all_library_loans():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''SELECT users.first_name, users.last_name, books.title 
                      FROM loans 
                      JOIN users ON loans.user_id = users.id 
                      JOIN books ON loans.book_isbn = books.isbn''')
    loans = cursor.fetchall()
    conn.close()
    return loans

def main():
    init_db()
    print("Välkommen till Biblioteket!")
    
    # Användarregistrering
    fname = input("Ange förnamn: ")
    lname = input("Ange efternamn: ")
    bdate = input("Ange födelsedatum (ÅÅÅÅMMDD): ")
    
    user_data = register_user(fname, lname, bdate)
    
    # Spara användare i DB
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (first_name, last_name, p_num, age) VALUES (?, ?, ?, ?)",
                       (user_data['first_name'], user_data['last_name'], user_data['p_num'], user_data['age']))
        conn.commit()
        user_id = cursor.lastrowid
        print(f"\nKonto skapat! Personnummer: {user_data['p_num']}, Ålder: {user_data['age']}")
    except sqlite3.IntegrityError:
        print("Användaren finns redan.")
        return
    finally:
        conn.close()

    # Huvudmeny
    while True:
        print("\n--- MENY ---")
        print("1. Låna en bok")
        print("2. Visa mina lånade böcker (Mitt konto)")
        print("3. Visa alla lån (Bibliotekets sida)")
        print("4. Avsluta")
        val = input("Välj ett alternativ: ")

        if val == "1":
            books = show_available_books()
            if not books:
                print("Inga böcker tillgängliga.")
                continue
            print("\nTILLGÄNGLIGA BÖCKER:")
            for idx, b in enumerate(books):
                print(f"[{idx}] {b[1]} av {b[2]} (ISBN: {b[0]})")
            
            try:
                book_choice = int(input("Välj siffra för att låna: "))
                selected_isbn = books[book_choice][0]
                if loan_book(user_id, selected_isbn):
                    print("Boken har lånats ut!")
                else:
                    print("Misslyckades. Boken kan redan vara utlånad.")
            except (ValueError, IndexError):
                print("Ogiltigt val.")

        elif val == "2":
            my_loans = show_user_loans(user_id)
            print("\nDINA LÅN:")
            for b in my_loans:
                print(f"- {b[0]} av {b[1]}")
                
        elif val == "3":
            all_loans = show_all_library_loans()
            print("\nBIBLIOTEKETS LOGG (ALLA LÅN):")
            for l in all_loans:
                print(f"Användare: {l[0]} {l[1]} har lånat '{l[2]}'")
                
        elif val == "4":
            print("Hej då!")
            break

if __name__ == "__main__":
    main()
