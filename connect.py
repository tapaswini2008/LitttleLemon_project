import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="LittleLemonDB"
)

if connection.is_connected():
    print("Successfully connected to LittleLemonDB!")

connection.close()
