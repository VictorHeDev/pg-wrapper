import psycopg

DB_NAME="postgres"
USER="postgres"
PASSWORD="password"
HOST="localhost"
PORT="5432"

def connect_to_db(host: str, user: str, password: str):
    connection = psycopg.connect(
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
