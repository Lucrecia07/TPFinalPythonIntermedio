# Los modelos son los que interactúan directamente con la DB.
import sqlite3
from typing import List, Optional

# Creación de la clase CustomerModel.
class CustomerModel:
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
        cursor.execute("SELECT id, name, email, phone FROM customers ORDER BY id DESC")
        return cursor.fetchall()

    @staticmethod
    def create(conn: sqlite3.Connection, name: str, email: str, phone: Optional[str]) -> int:
        """
        Función para crear un cliente.
        """
        cursor = conn.cursor()
        cursor.execute("INSERT INTO customers (name, email, phone) VALUES (?,?,?)", (name,
        email, phone))
        # Guardar los cambios.
        conn.commit()
        # Retornar el id de la última fila creada.
        return cursor.lastrowid

    @staticmethod
    def delete(conn: sqlite3.Connection, customers_id: int) -> bool:
        """
        Función para borrar un cliente.
        """
        cursor = conn.cursor()
        cursor.execute("DELETE FROM customers WHERE id = ?", (customers_id,))
        # Guardar los cambios
        conn.commit()
        # Verificar si se efectuó el borrado del cliente.
        return cursor.rowcount > 0