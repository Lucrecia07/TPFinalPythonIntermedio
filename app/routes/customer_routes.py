# Librerías para el manejo de las rutas.
from fastapi import APIRouter, Depends, status, HTTPException
import sqlite3
from typing import List

# Para utilizar la DB.
from app.database import get_db_connection
from app.models.customer import CustomerModel
from app.views import CustomerCreate, CustomerResponse

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.get("/", response_model=List[CustomerResponse])
def get_customers(db: sqlite3.Connection = Depends(get_db_connection)):
    return [dict(r) for r in CustomerModel.get_all(db)]

# Definición de la función post_customer
@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(data: CustomerCreate, db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Creación de un nuevo cliente.
    """
    clean_email = data.email.strip().lower()
    if not clean_email:
        raise HTTPException(status_code=400, detail="El email del cliente es obligatorio.")

    try:
        c_id = CustomerModel.create(db, data.name, clean_email, data.phone)
        return {**data.model_dump(), "email": clean_email, "id": c_id}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Ya existe un cliente registado con ese email.")

# Definición de la función delete_customer
@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: sqlite3.Connection = Depends(get_db_connection)):
    """
    Borrar un cliente.
    """
    try:
        deleted = CustomerModel.delete(db, customer_id)
        # En caso de que de algún error, lanzar una excepcion.
        if not deleted:
            raise HTTPException(status_code=404, detail="Cliente no encontrado.")
        return {"detail": "Cliente eliminado."}
    except sqlite3.IntegrityError: # Si el cliente ya tiene una venta, no lo vamos a poder borrar, por integridad referencial.
        raise HTTPException(status_code=400, detail="No se puede eliminar un cliente con una venta asociada.")