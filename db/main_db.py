import sqlite3
from config import db_path
from db import queries

def init_db():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_PRODUCTS)
    conn.commit()
    conn.close()

def add_product(name, quantity):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.INSERT_PRODUCT, (name, quantity))
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    return product_id

def get_products(filter_type="all"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    if filter_type == "bought":
        cursor.execute(queries.SELECT_PRODUCTS_BOUGHT)
    elif filter_type == "not_bought":
        cursor.execute(queries.SELECT_PRODUCTS_NOT_BOUGHT)
    else:
        cursor.execute(queries.SELECT_PRODUCTS_ALL)
    products = cursor.fetchall()
    conn.close()
    return products

def set_bought(product_id, bought):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.UPDATE_PRODUCT_BOUGHT, (bought, product_id))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_PRODUCT, (product_id,))
    conn.commit()
    conn.close()
