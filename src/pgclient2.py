from sqlalchemy import create_engine
from datetime import datetime
import psycopg2

DB_NAME="postgres"
USER="postgres"
PASSWORD="password"
HOST="localhost"
PORT="5432"

CONN_STR = "postgresql+psycopg2://root:password@postgres_db:5432/users"
def get_pg_tables():
    engine = create_engine(CONN_STR)
    connection = engine.connect()
    res = connection.execute("SELECT * FROM pg_catalog.pg_tables;")
    return res

def connect_to_db(host: str, user: str, password: str):
    connection = psycopg2.connect(
        dbname=DB_NAME,
        user=user,
        password=password,
        host=host,
        port=PORT
    )

    return connection


def print_pg_records():
    connection = connect_to_db(
        host=HOST,
        user=USER,
        password=PASSWORD
    )
    cursor = connection.cursor()
    cursor.execute("SELECT version();")
    record = cursor.fetchone()
    print("You are connected to - ", record, "\n")

    cursor.close()
    connection.close()
