import mysql.connector
from mysql.connector import Error


def get_connection():

    try:

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="072329",
            database="smart_inventory"
        )

        return connection

    except Error as e:

        print("Database Connection Error:", e)

        return None

def get_products():

    connection = get_connection()

    if connection is None:
        return []

    try:

        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM products ORDER BY id"

        cursor.execute(query)

        products = cursor.fetchall()

        return products

    except Error as e:

        print("Fetch Products Error:", e)

        return []

    finally:

        cursor.close()
        connection.close()


def add_product(product):

    connection = get_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        query = """
            INSERT INTO products
            (name, category, price, stock, minimum_stock, ideal_stock)

            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            product["name"],
            product["category"],
            product["price"],
            product["stock"],
            product["minimum"],
            product["ideal"]
        )

        cursor.execute(query, values)

        connection.commit()

        return cursor.lastrowid

    except Error as e:

        connection.rollback()

        print("Add Product Error:", e)

        return False

    finally:

        cursor.close()
        connection.close()


def update_product(product):

    connection = get_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        query = """
            UPDATE products

            SET name=%s,
                category=%s,
                price=%s,
                stock=%s,
                minimum_stock=%s,
                ideal_stock=%s

            WHERE id=%s
        """

        values = (
            product["name"],
            product["category"],
            product["price"],
            product["stock"],
            product["minimum"],
            product["ideal"],
            product["id"]
        )

        cursor.execute(query, values)

        connection.commit()

        return cursor.rowcount >= 0

    except Error as e:

        connection.rollback()

        print("Update Product Error:", e)

        return False

    finally:

        cursor.close()
        connection.close()


def delete_product(product_id):

    connection = get_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        query = "DELETE FROM products WHERE id=%s"

        cursor.execute(query, (product_id,))

        connection.commit()

        return cursor.rowcount > 0

    except Error as e:

        connection.rollback()

        print("Delete Product Error:", e)

        return False

    finally:

        cursor.close()
        connection.close()