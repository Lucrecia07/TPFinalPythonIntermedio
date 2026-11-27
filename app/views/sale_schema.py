from pydantic import BaseModel, Field
from typing import List

# Creación de la clase SaleDetailCreate, que hereda de BaseModel.
# BaseModel es la clase de donde van a heredar todos los contratos del JSON.
# Field es una función que sirve para aplicar reglas avanzadas a los atributos.
class SaleDetailCreate(BaseModel):
    """
    Clase para la definición de la estructura requerida para cada renglón de una venta, es decir,
    el cuerpo de la venta, el detalle de la factura.
    Un detalle individual que el cliente va a enviar al vendedor.
    """
    # Campo product_id. Es obligatorio y valida que sea un valor mayor a cero.
    product_id: int = Field(...,gt=0)
    # Campo quantity. Es obligatorio y valida que sea un valor mayor a cero.
    quantity: int = Field(..., gt=0)

# Creación de la clase SaleCreate, que hereda de BaseModel.
class SaleCreate(BaseModel):
    """
    Clase para crear la venta, que va a estar ligada el cliente.
    """
    # Campo customer_id. Es obligatorio y valida que sea un valor mayor a cero.
    customer_id: int = Field(..., gt=0)
    # Campo items. Puede ser una lista, porque un cliente puede comprar más de un producto.
    # Es obligatorio y al menos debe contener un producto.
    items: List[SaleDetailCreate] = Field(..., min_length=1)

# Creación de la clase SaleDetailResponse.
class SaleDetailResponse(BaseModel):
    """
    Clase para crear el detalle que vamos a devolver en la respuesta.
    """
    # En este caso no necesitamos validar con Field, porque es una respuesta, donde le vamos 
    # a mandar información al usuario. El Field vamos a validar únicamente cuando enviemos información 
    # a la DB. Tenemos que validar, antes de guardar la información en la DB.

    id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: float
    subtotal: float

    class Config:
        """
        Esta subclase Config le va a permitir a la biblioteca de pydantic mapear no solo de un diccionario,
        sino también desde la DB.
        """
        from_attributes = True

# Creación de la clase SaleResponse.
class SaleResponse(BaseModel):
    id: int
    customer_id: int
    customer_name: str
    date: str
    total: float
    items: List[SaleDetailResponse] = []

    class Config:
        """
        Esta subclase Config le va a permitir a la biblioteca de pydantic mapear no solo de un diccionario,
        sino también desde la DB.
        """
        from_attributes = True