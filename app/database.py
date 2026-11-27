import sqlite3
# Generator nos ayuda a agregar Hints para funciones que utilicen yield.
from typing import Generator

# Creación de la base de datos inventory.bd.
DB_NAME = "inventory.db" # Constante con el nombre de la base de datos.

# Creación de la conexión.
def get_db_connection() -> Generator[sqlite3.Connection, None, None]: # Desde sqlite3.Connection, puede o no recibir o enviar información.
    """
    Función para poder conectarnos a la ddbb.
    Realiza un pedido para establecer la conexión. Le marcamos el hints con el Generation,
    y creamos la conexión adentro de la DB.
    """
    # Crear la conexión.
    conn = sqlite3.connect(DB_NAME, check_same_thread=False) # check_same_thread permite múltiples conexiones en múltiples hilos.
    # Conexión a row_factory. Envuelve los resultados de una tupla plana que vienen desde los registros en un objeto.
    conn.row_factory = sqlite3.Row
    # Activamos el PRAGMA de la foreign_keys para mantener la integridad referencial.
    conn.execute("PRAGMA foreign_keys = ON;") # Proteje la integridad de la DB.
    try:
        # Enviar la conexión si la tiene, sino envía None.
        yield conn # Pausa e intenta hacer la conexión a la DB.
    finally:
        # Cerrar la conexión de manera segura.
        conn.close()

# Creación de tablas.
def init_db() -> None: # Puede retornar un None en caso de que ocurra un problema.
    with sqlite3.connect(DB_NAME) as conn: # Trabajar sobre un with para dar contexto sobre sqlite3.connect.
        conn.execute("PRAGMA foreign_keys = ON;")
        cursor = conn.cursor() # Crea un cursor para poder movernos en la DB.

        # Creación de la tabla productos.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0
        )
        """)

        # Creación de la tabla clientes.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT
        )
        """)

        # Creación de la tabla ventas.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            total REAL NOT NULL DEFAULT 0.0,
            FOREIGN KEY (customer_id) REFERENCES customers (id) ON DELETE RESTRICT
        )
        """)

        # Creación de la tabla detalle de venta.
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS sale_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sale_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (sale_id) REFERENCES sales (id) ON DELETE CASCADE,
            FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT
        )
        """)
        # Confirmación y guardado de forma permanente.
        conn.commit()

# init_db()