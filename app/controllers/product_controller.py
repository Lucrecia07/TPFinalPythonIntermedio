import sqlite3
# Manejador de errores 
from fastapi import HTTPException, status
from app.models.product import ProductModel
from app.views import ProductCreate, ProductUpdate

class ProductController:

    # Definición de la función list_products
    @staticmethod
    def list_products(conn: sqlite3.Connection):
        """
        Lista los productos.
        """
        # Devolución de todas las filas del listados de productos.
        rows = ProductModel.get_all(conn)
        # Devuelve un diccionario de cada fila.
        return [dict(row) for row in rows]

    # Definición de la función get_product 
    @staticmethod
    def get_product(conn: sqlite3.Connection, product_id: int): 
        """
        Devuelve una fila del producto con id solicitado.
        """
        row = ProductModel.get_by_id(conn, product_id)
        # Si no devuelve nada, lanzar la excepción.
        if not row:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID {product_id} no se encuentra."
            )
        return dict(row)

     # Definición de la función create_product
    @staticmethod
    def create_product(conn: sqlite3.Connection, date: ProductCreate):
        """
        Crea un nuevo producto.
        """
        new_id = ProductModel.create(conn, date.name, date.price, date.stock)
        # Desempaquetar y volcar la información en un diccionario.
        # Satisfacer el formato de Response.
        return{**date.model_dump(), "id": new_id}

    # Definición de la función update_product
    @staticmethod
    def update_product(conn: sqlite3.Connection, product_id: int, date: ProductUpdate):
        """
        Modificación de un producto específico según ID.
        """
        update = ProductModel.update(conn, product_id, date.name, date.price, date.stock)
        # Si surge algún problema que no se puede hacer el update, lanzar una excepción.
        if not update:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID {product_id} no se encuentra."
            )
        # Desempaquetar y volcar la información en un diccionario.
        return {**date.model_dump(), "id": product_id}

    # Definición de la función delete_product
    @staticmethod
    def delete_product(conn: sqlite3.Connection, product_id: int):
        """
        Eliminar un producto específico según ID.
        """
        row = ProductModel.get_by_id(conn, product_id)
        delete = ProductModel.delete(conn, product_id)
        if not delete:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Producto con ID {product_id} no se encuentra."
            )
        if delete:
            raise HTTPException(
                status_code=status.HTTP_200_OK,
                detail=f"Producto con ID {product_id} eliminado exitosamente."
            )
        return dict(row)