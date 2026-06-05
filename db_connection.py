# db_connection.py
# Handles MySQL connection using mysql-connector-python

import mysql.connector
from mysql.connector import Error

def get_connection():
    """
    Returns a MySQL database connection.
    Update the credentials below to match your local MySQL setup.
    """
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="yourpassword",        # your MySQL username
            password="root",  # your MySQL password
            database="library_db"
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"[ERROR] Could not connect to database: {e}")
        return None
