# Librerías para el manejo de las rutas.
from fastapi import APIRouter, Depends, status
import sqlite3
from typing import List

# Para utilizar la DB.
from app.database import get_db_connection
# Para interactuar con el controlador.
from app.controllers.product_controller import ProductController
# Para crear las rutas de la respuesta, creación y actualización del producto.
from app.views import ProductResponse, ProductCreate, ProductUpdate

# Intanciar el APIRouter.
# prefix asigna la ruta base.
# tags agrupa todas la operaciones en la documentación interactiva.
router = APIRouter(prefix="/products", tags=["Products"])

# Los decoradores asocian las funciones a los HTTP correspondientes.

@router.get("/", response_model=List[ProductResponse])
def get_products(db: sqlite3.Connection = Depends(get_db_connection)):
    # Devolver un listado de los productos de la conexión a la DB.
    return ProductController.list_products(db)

# Enviamos el product_id del producto que se requiere.
@router.get("/{product_id}", response_model=ProductResponse) 
def get_product(product_id: int, db: sqlite3.Connection = Depends(get_db_connection)):
    return ProductController.get_product(db, product_id)

# Definición de la función post_product
@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Creación de un nuevo producto.
    """
    return ProductController.create_product(db, product)

# Definición de la función put_product
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Modificación de un producto.
    """
    return ProductController.update_product(db, product_id, product )

# Definición de la función delete_product
@router.delete("/{product_id}", response_model=ProductResponse, status_code=status.HTTP_200_OK)
def delete_product(product_id: int, db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Borrar un producto.
    """
    return ProductController.delete_product(db, product_id)