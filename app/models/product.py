# Los modelos son los que interactúan directamente con la DB.
import sqlite3
from typing import List, Optional

# Creación de la clase ProductModel.
class ProductModel:
    """
    """
    
    # El decorador @staticmethod permite interactuar directamente con la DB sin instanciar la clase 
    # para poder interactuar con los métodos.
    # Definición de la función get_all
    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[sqlite3.Row]:
        """
        Devuelve una lista de los registros que queremos obtener.
        """
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, stock FROM products ORDER BY id DESC")
        return cursor.fetchall()

    # Definición de la función get_by_id
    @staticmethod
    def get_by_id(conn: sqlite3.Connection, product_id: int) -> Optional[sqlite3.Row]:
        """
        Trae de la DB los campos de un producto específico.
        """
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, stock FROM products WHERE id = ?",
        (product_id,))
        return cursor.fetchone()

    @staticmethod
    def create(conn: sqlite3.Connection, name: str, price: float, stock: int) -> int:
        """
        Función para crear un producto.
        """
        cursor = conn.cursor()
        cursor.execute("INSERT INTO products (name, price, stock) VALUES (?,?,?)", (name,
        price, stock))
        # Guardar los cambios.
        conn.commit()
        # Retornar el id de la última fila creada.
        return cursor.lastrowid

    @staticmethod
    def update(conn: sqlite3.Connection, product_id: int, name: str, price: float, stock:
    int) -> bool:
        """
        Función para modificar un producto.
        """
        cursor = conn.cursor()
        cursor.execute("UPDATE products SET name = ?, price = ?, stock = ? WHERE id = ?", 
        (name, price, stock, product_id))
        # Guardar los cambios.
        conn.commit()
        # Verificar si se efectuó o no la modificación.
        return cursor.rowcount > 0

    @staticmethod
    def delete(conn: sqlite3.Connection, product_id: int) -> bool:
        """
        Función para borrar un producto.
        """
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        # Guardar los cambios
        conn.commit()
        # Verificar si se efectuó el borrado del producto.
        return cursor.rowcount > 0