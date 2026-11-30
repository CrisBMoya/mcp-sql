from app.db.queries import (
    MYSQL_LIST_TABLES_QUERY, MYSQL_DESCRIBE_TABLE_COLUMNS_QUERY,
    MYSQL_DESCRIBE_TABLE_INDEXES_QUERY,
    MYSQL_LIST_DATABASES_QUERY,
    POSTGRESQL_DESCRIBE_TABLE_COLUMNS_QUERY,
    POSTGRESQL_DESCRIBE_TABLE_INDEXES_QUERY, POSTGRESQL_LIST_DATABASES_QUERY,
    POSTGRESQL_LIST_TABLES_QUERY
)
from app.db.conn import get_mysql_connection, get_postgres_connection


class DatabaseConnection:
    def __init__(self, db_type: str, **kwargs):
        """
        Initialize a database connection.

        Args:
            db_type: Either "mysql" or "postgresql"
            **kwargs: Additional arguments passed to the connection function
        """
        db_type = db_type.lower()
        if db_type == "mysql":
            self.connection = get_mysql_connection(**kwargs)
            self.db_type = "mysql"
        elif db_type == "postgresql":
            self.connection = get_postgres_connection(**kwargs)
            self.db_type = "postgresql"
        else:
            raise ValueError(f"Unsupported database type: {db_type}. Use 'mysql' or 'postgresql'")

    def get_connection(self):
        return self.connection

    def list_tables(self, database: str) -> dict:
        """List all tables in a database"""
        try:
            query = MYSQL_LIST_TABLES_QUERY if self.db_type == "mysql" else POSTGRESQL_LIST_TABLES_QUERY
            with self.connection.cursor() as cursor:
                cursor.execute(query, (database,))
                tables = cursor.fetchall()
                return {"success": True, "database": database, "query":query, "results": tables}
        except Exception as e:
            return {"success": False, "error": str(e), "database": database, "query":query}

    def describe_table(self, database: str, table: str) -> dict:
        """Get detailed information about a table's structure"""
        try:
            with self.connection.cursor() as cursor:
                columns_query = MYSQL_DESCRIBE_TABLE_COLUMNS_QUERY if self.db_type == "mysql" else POSTGRESQL_DESCRIBE_TABLE_COLUMNS_QUERY
                cursor.execute(columns_query, (database, table))
                columns = cursor.fetchall()

                indexes_query = MYSQL_DESCRIBE_TABLE_INDEXES_QUERY if self.db_type == "mysql" else POSTGRESQL_DESCRIBE_TABLE_INDEXES_QUERY
                cursor.execute(indexes_query, (database, table))
                indexes = cursor.fetchall()

                return {
                    "success": True,
                    "database": database,
                    "query":columns_query +"\n"+ indexes_query,
                    "results": {"table":table, "columns":columns, "indexes":indexes},
                }
        except Exception as e:
            return {"success": False, "error": str(e), "database":database, "query":columns_query +"\n"+ indexes_query}

    def list_databases(self) -> dict:
        """List all databases"""
        try:
            query = MYSQL_LIST_DATABASES_QUERY if self.db_type == "mysql" else POSTGRESQL_LIST_DATABASES_QUERY
            with self.connection.cursor() as cursor:
                cursor.execute(query)
                databases = cursor.fetchall()
                return {"success": True, "database":None, "query":query, "results": databases}
        except Exception as e:
            return {"success": False, "error": str(e), "database": "", "query":query}

    def execute_query(self, sql: str, database: str = None) -> dict:
        """Execute a custom SQL query"""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(sql)
                results = cursor.fetchall()
                return {
                    "success": True,
                    "database": database,
                    "query": sql,
                    "results": results
                }
        except Exception as e:
            return {"success": False, "error": str(e), "database":database, "query":sql}