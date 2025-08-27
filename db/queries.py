CREATE_PRODUCTS = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        bought INTEGER DEFAULT 0
    )
"""

INSERT_PRODUCT = "INSERT INTO products (name, quantity) VALUES (?, ?)"

SELECT_PRODUCTS_ALL = "SELECT id, name, quantity, bought FROM products"
SELECT_PRODUCTS_BOUGHT = "SELECT id, name, quantity, bought FROM products WHERE bought = 1"
SELECT_PRODUCTS_NOT_BOUGHT = "SELECT id, name, quantity, bought FROM products WHERE bought = 0"

UPDATE_PRODUCT_BOUGHT = "UPDATE products SET bought = ? WHERE id = ?"

DELETE_PRODUCT = "DELETE FROM products WHERE id = ?"
