import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="pravin2307",
        database="findora"
    )
    return connection