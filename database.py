import mysql.connector
from config import DB_CONFIG

def get_db_connection():
    """Create and return a database connection"""
    connection = mysql.connector.connect(**DB_CONFIG)
    return connection

def execute_query(query, params=None):
    """Execute a query that doesn't return data (INSERT, UPDATE, DELETE)"""
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute(query, params or ())
    connection.commit()
    cursor.close()
    connection.close()
    return cursor.lastrowid

def fetch_query(query, params=None):
    """Execute a query that returns data (SELECT)"""
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(query, params or ())
    result = cursor.fetchall()
    cursor.close()
    connection.close()
    return result
