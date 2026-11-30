from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
load_dotenv(override=True)
from app.utilities import DatabaseConnection


mcp = FastMCP("mcp-sql")

@mcp.tool()
def list_tables(database: str, db_type: str) -> dict:
    """List all tables in a database.

    Args:
        database: The name of the database to query (e.g. myapp_db).
                  IMPORTANT: Provide the name strictly without quotes.
        db_type: The type of database (e.g. mysql, postgresql).

    Returns:
        dict: A dictionary containing the list of tables and metadata.
    """
    db_type = db_type.strip("'").strip('"')
    con_clas = DatabaseConnection(db_type)
    return con_clas.list_tables(database)

@mcp.tool()
def describe_table(table: str, database: str, db_type: str) -> dict:
    """Get detailed information about a table's structure.

    Args:
        table: The name of the table to describe (e.g. users).
               IMPORTANT: Provide the name strictly without quotes.
        database: The name of the database containing the table (e.g. myapp_db).
                  IMPORTANT: Provide the name strictly without quotes.
        db_type: The type of database (e.g. mysql, postgresql).

    Returns:
        dict: A dictionary containing column definitions, indexes, and table metadata.
    """

    db_type = db_type.strip("'").strip('"')
    database = database.strip("'").strip('"')
    table = table.strip("'").strip('"')
    con_clas = DatabaseConnection(db_type)
    return con_clas.describe_table(table, database)
    

@mcp.tool()
def list_databases(db_type: str) -> dict:
    """List all databases on the SQL server.

    Args:
        db_type: The type of database (e.g. mysql, postgresql).

    Returns:
        dict: A dictionary containing a list of available databases and count.
    """
    db_type = db_type.strip("'").strip('"')
    con_clas = DatabaseConnection(db_type)
    return con_clas.list_databases()


@mcp.tool()
def execute_query(sql: str, database: str, db_type: str) -> dict:
    """Execute a custom SQL query and return the results.

    Executes arbitrary SQL queries against the specified database. Use with caution
    for write operations.

    Args:
        sql: The SQL query string to execute (e.g. SELECT * FROM users WHERE id = 1).
        database: The name of the database to execute the query against (e.g. myapp_db).
                  IMPORTANT: Provide the name strictly without quotes.
        db_type: The type of database (e.g. mysql, postgresql).

    Returns:
        dict: A dictionary with 'success' flag, query results, and metadata.
    """
    
    db_type = db_type.strip("'").strip('"')
    database = database.strip("'").strip('"')
    con_clas = DatabaseConnection(db_type)
    return con_clas.execute_query(sql, database)
