import pymysql
import pymysql.cursors
import ssl

from app.config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD

def get_mysql_connection(database=None):
    # Create an SSL context that ignores verification
    ssl_ctx = ssl.create_default_context()
    ssl_ctx.check_hostname = False
    ssl_ctx.verify_mode = ssl.CERT_NONE

    return pymysql.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=database,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor,
        ssl=ssl_ctx  # Pass the context object here
    )
