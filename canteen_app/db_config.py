import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",          
    "database": "canteen_db",
    "charset": "utf8mb4"
}

def get_connection():
    """Возвращает новое соединение с БД."""
    return mysql.connector.connect(**DB_CONFIG)