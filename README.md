# 📚 Library Management System

A simple CLI-based Library Management System built with **Python** and **MySQL**. Supports full CRUD operations for managing book inventory and member records.

## 🛠 Tech Stack

- **Python 3.x**
- **MySQL**
- **mysql-connector-python**

## 📁 Project Structure

```
library-management-system/
│
├── schema.sql          # Database and table setup
├── db_connection.py    # MySQL connection helper
├── books.py            # CRUD operations for books
├── members.py          # CRUD operations for members
├── main.py             # Entry point with CLI menu
├── requirements.txt    # Python dependencies
└── README.md
```

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/your-username/library-management-system.git
cd library-management-system
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up the database**

Open MySQL and run:
```bash
mysql -u root -p < schema.sql
```

**4. Update credentials**

In `db_connection.py`, update your MySQL username and password:
```python
connection = mysql.connector.connect(
    host="localhost",
    user="root",           # your username
    password="yourpassword",  # your password
    database="library_db"
)
```

**5. Run the app**
```bash
python main.py
```

## 💡 Features

- Add, view, update, and delete **books** (title, author, genre, quantity)
- Add, view, update, and delete **members** (name, email, phone)
- Parameterized SQL queries (safe from SQL injection)
- Simple terminal-based menu navigation

## 📸 Sample Output

```
========================================
   Library Management System
========================================

Main Menu
1. Manage Books
2. Manage Members
0. Exit
Choose:
```
"# Library-management-system" 
