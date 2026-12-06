from database import get_connection

connection = get_connection()

if connection:
    print("MySQL Database Connected Successfully!")

    connection.close()
else:
    print("Database Connection Failed!")