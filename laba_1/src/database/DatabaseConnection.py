import mysql.connector
from src.config import config

class DatabaseConnection:
    _connected = None

    def __new__(cls):
        if cls._connected is None:
            cls._connected = super().__new__(cls)
        return cls._connected

    def __init__(self):
        if not hasattr(self, 'connector'):
            self.connector = mysql.connector.connect(
                host=config.host,
                user=config.user,
                password=config.password,
                database=config.database,
                charset=config.charset
            )

    def get_connection(self):
        return self.connector

    def close_connection(self):
        if hasattr(self, 'connector') and self.connector.is_connected():
            self.connector.close()

database_connection = DatabaseConnection()