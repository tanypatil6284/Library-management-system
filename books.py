# books.py
# CRUD operations for the books table

from db_connection import get_connection


def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    genre = input("Enter genre: ")
    quantity = int(input("Enter quantity: "))

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    query = "INSERT INTO books (title, author, genre, quantity) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (title, author, genre, quantity))
    conn.commit()
    print(f"\n[+] '{title}' added successfully!")
    cursor.close()
    conn.close()


def view_books():
    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    if not books:
        print("\nNo books found in the inventory.")
    else:
        print("\n{:<5} {:<30} {:<25} {:<15} {:<8}".format(
            "ID", "Title", "Author", "Genre", "Qty"))
        print("-" * 85)
        for book in books:
            print("{:<5} {:<30} {:<25} {:<15} {:<8}".format(
                book[0], book[1], book[2], book[3] or "N/A", book[4]))

    cursor.close()
    conn.close()


def update_book():
    view_books()
    book_id = int(input("\nEnter book ID to update: "))
    print("What do you want to update?")
    print("1. Title  2. Author  3. Genre  4. Quantity")
    choice = input("Choice: ")

    fields = {
        "1": ("title", "New title: "),
        "2": ("author", "New author: "),
        "3": ("genre", "New genre: "),
        "4": ("quantity", "New quantity: "),
    }

    if choice not in fields:
        print("Invalid choice.")
        return

    field, prompt = fields[choice]
    new_value = input(prompt)

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    query = f"UPDATE books SET {field} = %s WHERE id = %s"
    cursor.execute(query, (new_value, book_id))
    conn.commit()

    if cursor.rowcount:
        print(f"\n[✓] Book ID {book_id} updated successfully!")
    else:
        print(f"\n[!] No book found with ID {book_id}.")

    cursor.close()
    conn.close()


def delete_book():
    view_books()
    book_id = int(input("\nEnter book ID to delete: "))
    confirm = input(f"Are you sure you want to delete book ID {book_id}? (yes/no): ")

    if confirm.lower() != "yes":
        print("Deletion cancelled.")
        return

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
    conn.commit()

    if cursor.rowcount:
        print(f"\n[✓] Book ID {book_id} deleted successfully!")
    else:
        print(f"\n[!] No book found with ID {book_id}.")

    cursor.close()
    conn.close()
