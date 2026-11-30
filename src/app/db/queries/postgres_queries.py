POSTGRESQL_LIST_TABLES_QUERY = """
SELECT table_name FROM information_schema.tables WHERE table_schema = %s AND table_type = 'BASE TABLE'
"""

POSTGRESQL_DESCRIBE_TABLE_COLUMNS_QUERY = """
    SELECT
        column_name,
        data_type,
        is_nullable,
        column_default
    FROM
        information_schema.columns
    WHERE
        table_name = %s
        AND
        table_schema = %s
        """

POSTGRESQL_DESCRIBE_TABLE_INDEXES_QUERY = """
 SELECT * FROM information_schema.table_constraints
    WHERE table_constraints.table_schema = %s
    and table_name = %s
"""


POSTGRESQL_LIST_DATABASES_QUERY = """
SELECT schema_name from information_schema.schemata
"""