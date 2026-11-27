# Librerías para el manejo de las rutas.
from fastapi import APIRouter, Depends, status
import sqlite3
from typing import List

# Para utilizar la DB.
from app.database import get_db_connection
from app.models.sale import SaleModel
from app.views import SaleCreate, SaleResponse

router = APIRouter(prefix="/sales", tags=["Sales"])

# Importante: Las ventas no se borran ni modificar, solo consultamos y creamos.

@router.get("/", response_model=List[SaleResponse])
def get_sales(db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Devuelve un listado de las ventas.
    """
    # Devolver un listado de las ventas de la conexión a la DB.
    return SaleModel.get_all(db)

# Crear una venta.
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_sale(data: SaleCreate, db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Creación de una venta.
    La venta tiene dos partes: la cabecera y la descripción.
    """
    # Listar cada uno de los items de todos los items.
    # Convertir cada objeto del tipo SaleDetailCreate, que están presentes en la lista que vamos a recibir.
    # Lo convertimos a un diccionario en Python para que sea más accesible antes de enviarlo al modelo transaccional.
    items_dicts = [i.model_dump() for i in data.items]
    sale_id = SaleModel.create_transaction(db, data.customer_id, items_dicts)
    return {"message": "Venta procesada exitosamente.", "sale_id": sale_id}