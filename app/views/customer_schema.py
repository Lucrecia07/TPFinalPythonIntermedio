from pydantic import BaseModel, Field
from typing import Optional

# Creación de la clase CustomerBase, que hereda de BaseModel.
# BaseModel es la clase de donde van a heredar todos los contratos del JSON.
# Field es una función que sirve para aplicar reglas avanzadas a los atributos.
class CustomerBase(BaseModel):
    """
    Clase para definir el modelo base con los campos campartidos entre las diferentes peticiones,
    (creación y respuesta).
    Tiene la lógica de todos los clientes.
    """
    # Campo name. Obligatorio y un rango de caracteres que admite,
    # min 1 caracter y max 150 caracteres. (No puede recibir un campo vacío).
    name: str = Field(...,min_length=1,max_length=150)
    # Campo mail. Obligatorio con un rango entre 1 y 150 caracteres.
    email: str = Field(...,min_length=1,max_length=150)
    # Campo phone. Puede o no tener información, pero si tiene, es un string,
    # con un max de 50 caracteres.
    phone: Optional[str] = Field(None,max_length=50)

# Creación de la clase CustomerCreate.
class CustomerCreate(CustomerBase):
    """
    Clase que hereda de CustomerBase.
    Esta clase se va a utilizar en la validación del cuerpo de los POST, para crear un cliente.
    """
    pass

# Creación de la clase CustomerResponse.
class CustomerResponse(CustomerBase):
    """
    Clase que hereda de CustomerBase.

    """
    # Este campo no necesita validación con Field, porque lo vamos a tener en la base de datos.
    # El id lo vamos a sacar de la tabla cliente de la DB.
    # Como es autoincremental, va a ser un valor entero y no vacío.
    id: int

    # Subclase Config dentro de la clase CustomerResponse.
    # Es una subclase de Configuración, que le permite a pydantic mapear los valores del eschema desde los objetos.
    class Config:
        """
        Esta subclase Config le va a permitir a la biblioteca de pydantic mapear no solo de un diccionario,
        sino también desde la DB.
        """
        from_attributes = True