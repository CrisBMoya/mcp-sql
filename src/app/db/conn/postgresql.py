import psycopg2
from typing import Optional
from app.config import (
    POSTGRES_SERVER,
    POSTGRES_USER,
    POSTGRES_PASSWORD,
    POSTGRES_DATABASE
)

def get_postgres_connection(
    host: Optional[str] = None,
    port: Optional[int] = None,
    database: Optional[str] = None,
    user: Optional[str] = None,
    password: Optional[str] = None,
    schema: Optional[str] = None
):
    """
    Create and return a PostgreSQL database connection.

    Parameters can be passed explicitly or read from config.py credentials:
    - POSTGRES_SERVER
    - POSTGRES_USER
    - POSTGRES_PASSWORD
    - POSTGRES_DATABASE

    Args:
        host: Database host address (defaults to POSTGRES_SERVER from config)
        port: Database port number (defaults to 5432)
        database: Database name (defaults to POSTGRES_DATABASE from config)
        user: Database user (defaults to POSTGRES_USER from config)
        password: Database password (defaults to POSTGRES_PASSWORD from config)
        schema: Database schema to set as search_path (optional)

    Returns:
        psycopg2.connection: Database connection object

    Raises:
        psycopg2.Error: If connection fails
    """
    connection_params = {
        'host': host or POSTGRES_SERVER,
        'port': port or 5432,
        'database': database or POSTGRES_DATABASE,
        'user': user or POSTGRES_USER,
        'password': password or POSTGRES_PASSWORD
    }

    if schema:
        connection_params['options'] = f'-c search_path={schema}'

    connection = psycopg2.connect(**connection_params)
    return connection