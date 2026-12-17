import os
from dotenv import load_dotenv

load_dotenv()

class DatabaseConfig:
    host: str = os.getenv("DB_HOST")
    port: int = int(os.getenv("DB_PORT"))
    user: str = os.getenv("DB_USER")
    password: str = os.getenv("DB_PASSWORD")
    database: str = os.getenv("DB_NAME")
    charset: str = "utf8mb4"
    pool_size: int = int(os.getenv("DB_POOL_SIZE"))
    pool_name: str = os.getenv("DB_POOL_NAME")
    log_level: str = os.getenv("LOG_LEVEL")

config = DatabaseConfig()