MYSQL_LIST_TABLES_QUERY = """
SELECT
    TABLE_NAME as table_name,
    TABLE_TYPE as table_type,
    TABLE_ROWS as estimated_rows
FROM information_schema.TABLES
WHERE TABLE_SCHEMA = %s
ORDER BY TABLE_NAME
"""

MYSQL_DESCRIBE_TABLE_COLUMNS_QUERY = """
SELECT
    COLUMN_NAME as column_name,
    COLUMN_TYPE as column_type,
    DATA_TYPE as data_type,
    IS_NULLABLE as is_nullable,
    COLUMN_DEFAULT as column_default,
    COLUMN_KEY as key_type
FROM information_schema.COLUMNS
WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s
ORDER BY ORDINAL_POSITION
"""

MYSQL_DESCRIBE_TABLE_INDEXES_QUERY = """
SELECT
    INDEX_NAME as index_name,
    COLUMN_NAME as column_name,
    NON_UNIQUE as non_unique,
    SEQ_IN_INDEX as sequence,
    INDEX_TYPE as index_type
FROM information_schema.STATISTICS
WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s
ORDER BY INDEX_NAME, SEQ_IN_INDEX
"""

MYSQL_LIST_DATABASES_QUERY = """
SELECT
    SCHEMA_NAME as database_name
FROM information_schema.SCHEMATA
WHERE SCHEMA_NAME NOT IN ('information_schema', 'mysql', 'performance_schema', 'sys')
ORDER BY SCHEMA_NAME
"""