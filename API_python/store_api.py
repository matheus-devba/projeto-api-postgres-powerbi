import requests
from db import get_connection
import psycopg2

def get_connection():
    return psycopg2.connect(
    host = "localhost",
    database = "store_api",
    user = "postgres",
    password = "12345"
)

conn = get_connection()
cursor = conn.cursor()


def get_products():
    url_products = "https://fakestoreapi.com/products"

    response = requests.get(url_products).json()

    if response:
        for item in response:
            cursor.execute(
                """INSERT INTO products (id_products, title, price, rate, category)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (id_products) DO NOTHING;
                """, (
                    item['id'],
                    item['title'],
                    item['price'],
                    item['rating']['rate'],
                    item['category']
                )
            )
        conn.commit()
        conn.close()
        cursor.close()
        return 'Dados enviados com sucesso'


def get_carts():
    url_carts = 'https://fakestoreapi.com/carts'

    response = requests.get(url_carts).json()

    if response:
        for item in response:

            cursor.execute(
                """INSERT INTO carts (id_carts, date, client_id)
                    VALUES(%s, %s, %s)
                    ON CONFLICT (id_carts) DO NOTHING;
                """, (
                    item['id'],
                    item['date'],
                    item['userId']
                )
            )

        conn.commit()
        conn.close()
        cursor.close()
        return 'Dados enviados com sucesso'

def get_client():
    url_client = 'https://fakestoreapi.com/users'

    response = requests.get(url_client).json()

    for item in response:
        cursor.execute(
            """INSERT INTO client (client_id, lat, long, city, street, zip_code, first_name, last_name)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (client_id) DO NOTHING;
            """
        , (
            item['id'],
            item['address']['geolocation']['lat'],
            item['address']['geolocation']['long'],
            item['address']['city'],
            item['address']['street'],
            item['address']['zipcode'],
            item['name']['firstname'],
            item['name']['lastname']
        ))

    conn.commit()
    conn.close()
    cursor.close()
    return 'Dados enviados com sucesso'


def cart_itens():
    url_cart_itens = 'https://fakestoreapi.com/carts'

    response = requests.get(url_cart_itens).json()

    for data in response:
        for item in data['products']:
            cursor.execute(
                """INSERT INTO cart_itens (cart_id, product_id, quantity)
                VALUES (%s, %s, %s)
                ON CONFLICT (cart_id, product_id) DO NOTHING

                """,
                (
                    data['id'],
                    item['productId'],
                    item['quantity']
                )
            )

    conn.commit()
    conn.close()
    cursor.close()
    return 'Dados enviados com sucesso'

print(cart_itens())