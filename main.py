# main.py
# Entry point for the Library Management System

from books import add_book, view_books, update_book, delete_book
from members import add_member, view_members, update_member, delete_member


def books_menu():
    while True:
        print("\n------------- Manage Books --------------")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            update_book()
        elif choice == "4":
            delete_book()
        elif choice == "0":
            break
        else:
            print("Invalid option. Try again.")


def members_menu():
    while True:
        print("\n--- Manage Members ---")
        print("1. Add Member")
        print("2. View All Members")
        print("3. Update Member")
        print("4. Delete Member")
        print("0. Back")
        choice = input("Choose: ")

        if choice == "1":
            add_member()
        elif choice == "2":
            view_members()
        elif choice == "3":
            update_member()
        elif choice == "4":
            delete_member()
        elif choice == "0":
            break
        else:
            print("Invalid option. Try again.")


def main():
    print("=" * 40)
    print("   Library Management System")
    print("=" * 40)

    while True:
        print("\nMain Menu")
        print("1. Manage Books")
        print("2. Manage Members")
        print("0. Exit")
        choice = input("Choose: ")

        if choice == "1":
            books_menu()
        elif choice == "2":
            members_menu()
        elif choice == "0":
            print("\nGoodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
