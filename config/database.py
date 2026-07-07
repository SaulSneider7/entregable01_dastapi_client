import mysql.connector


def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ferreteria",
        port="3306",
        charset="utf8mb4",
        autocommit=True,
        connection_timeout=10,
        buffered=True
    )