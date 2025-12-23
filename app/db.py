import os
from psycopg import connect
from psycopg.rows import dict_row

def get_conn():
    host = os.getenv("DB_HOST", "localhost")
    port = int(os.getenv("DB_PORT", "5432"))
    db   = os.getenv("DB_NAME", "appdb")
    user = os.getenv("DB_USER", "appuser")
    pwd  = os.getenv("DB_PASSWORD", "apppass")
    return connect(
        host=host, port=port, dbname=db, user=user, password=pwd,
        row_factory=dict_row
    )
