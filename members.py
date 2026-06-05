# members.py
# CRUD operations for the members table

from db_connection import get_connection


def add_member():
    name = input("Enter member name: ")
    email = input("Enter member email: ")
    phone = input("Enter phone number: ")

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    query = "INSERT INTO members (name, email, phone) VALUES (%s, %s, %s)"
    try:
        cursor.execute(query, (name, email, phone))
        conn.commit()
        print(f"\n[+] Member '{name}' registered successfully!")
    except Exception as e:
        print(f"\n[ERROR] Could not add member: {e}")

    cursor.close()
    conn.close()


def view_members():
    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM members")
    members = cursor.fetchall()

    if not members:
        print("\nNo members registered yet.")
    else:
        print("\n{:<5} {:<25} {:<30} {:<15}".format(
            "ID", "Name", "Email", "Phone"))
        print("-" * 75)
        for member in members:
            print("{:<5} {:<25} {:<30} {:<15}".format(
                member[0], member[1], member[2], member[3] or "N/A"))

    cursor.close()
    conn.close()


def update_member():
    view_members()
    member_id = int(input("\nEnter member ID to update: "))
    print("What do you want to update?")
    print("1. Name  2. Email  3. Phone")
    choice = input("Choice: ")

    fields = {
        "1": ("name", "New name: "),
        "2": ("email", "New email: "),
        "3": ("phone", "New phone: "),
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
    query = f"UPDATE members SET {field} = %s WHERE id = %s"
    cursor.execute(query, (new_value, member_id))
    conn.commit()

    if cursor.rowcount:
        print(f"\n[✓] Member ID {member_id} updated successfully!")
    else:
        print(f"\n[!] No member found with ID {member_id}.")

    cursor.close()
    conn.close()


def delete_member():
    view_members()
    member_id = int(input("\nEnter member ID to delete: "))
    confirm = input(f"Are you sure you want to delete member ID {member_id}? (yes/no): ")

    if confirm.lower() != "yes":
        print("Deletion cancelled.")
        return

    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    cursor.execute("DELETE FROM members WHERE id = %s", (member_id,))
    conn.commit()

    if cursor.rowcount:
        print(f"\n[✓] Member ID {member_id} deleted successfully!")
    else:
        print(f"\n[!] No member found with ID {member_id}.")

    cursor.close()
    conn.close()
