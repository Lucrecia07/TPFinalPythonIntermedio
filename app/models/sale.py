import sqlite3
from typing import List, Dict
# Nos ayuda a cancelar una operación y manejar la excepción.
from fastapi import HTTPException

# Definición de la clase SaleModel.
class SaleModel:

    @staticmethod
    def create_transaction(conn: sqlite3.Connection, customer_id: int, items: List[Dict]) -> int:
        cursor = conn.cursor()
    
        try:
            # Validación del cliente.
            cursor.execute("SELECT id FROM customers WHERE id = ?", (customer_id,))
            if not cursor.fetchone():
                raise HTTPException(status_code=404, detail="Cliente no encontrado.")

            total_sale = 0.0
            processed_items = []

            for item in items:
                cursor.execute("SELECT name, price, stock FROM products WHERE id = ?", (item["product_id"],))
                prod = cursor.fetchone()
                # Validación del producto.
                if not prod:
                    raise HTTPException(status_code=404, detail=f"Producto {item['product_id']} no existe.")
                # Validación de suficiente stock.
                if prod["stock"] < item["quantity"]:
                    raise HTTPException(status_code=400, detail=f"Stock insuficiente para: {prod['name']}.")

                subtotal = prod["price"] * item["quantity"]
                total_sale += subtotal
                processed_items.append({
                    "product_id": item["product_id"],
                    "quantity": item["quantity"],
                    "unit_price": prod["price"],
                    "subtotal": subtotal
                })

            # Creación de la cabecera.
            cursor.execute("INSERT INTO sales (customer_id, total) VALUES (?,?)", (customer_id, total_sale))
            # Guardar el id de la cabecera, que va a ir en el detalle.
            sale_id = cursor.lastrowid

            # Guardar la información de cada producto dentro de la tabla del detalle de venta.
            for p_item in processed_items:
                cursor.execute("""

                INSERT INTO sale_details(sale_id, product_id, quantity, unit_price, subtotal) VALUES (?,?,?,?,?)
                """, (sale_id, p_item["product_id"], p_item["quantity"], p_item["unit_price"], p_item["subtotal"]))

                # Modificación del stock.
                cursor.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (p_item["quantity"], p_item["product_id"]))

            # Guardar los cambios.
            conn.commit()
            # Devolver el id.
            return sale_id
        
        except Exception:
            # Deshacer lo que hicimos antes de llegar al commit
            conn.rollback()
            raise

    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[dict]:
        """
        Devuelve una lista de los registros que queremos obtener.
        """
        cursor = conn.cursor()
        cursor.execute("""

        SELECT s.id, s.customer_id, c.name as customer_name, s.date, s.total
        FROM sales s
        JOIN customers c ON s.customer_id = c.id
        ORDER BY s.id DESC 
        """)

        # Para cada respuesta, vamos a tomar cada una de las filas, y la transformamos en un diccionario.
        sales = [dict(row) for row in cursor.fetchall()]

        for s in sales:
            cursor.execute("""

            SELECT sd.id, sd.product_id, p.name as product_name, sd.quantity, sd.unit_price, sd.subtotal
            FROM sale_details sd
            JOIN products p ON sd.product_id = p.id
            WHERE sd.sale_id = ?

            """, (s["id"],))
            s["items"] = [dict(d) for d in cursor.fetchall()]

        # Devolución de la venta.
        return sales