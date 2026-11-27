from pydantic import BaseModel, Field

# Creación de la clase ProductBase, que hereda de BaseModel.
# BaseModel es la clase de donde van a heredar todos los contratos del JSON.
# Field es una función que sirve para aplicar reglas avanzadas a los atributos.
class ProductBase(BaseModel):
    """
    Clase para definir el modelo base con los campos campartidos entre las diferentes peticiones,
    (creación, edición y respuesta).
    Tiene la lógica de todos los productos.
    """
    # Campo name con tres atributos, un dato obligatorio, y un rango de caracteres que admite,
    # min 1 caracter y max 100 caracteres. (No puede recibir un campo vacío).
    name: str = Field(...,min_length=1,max_length=100)
    # Campo price. Es obligatorio y valida que sea un valor mayor a cero. 
    price: float = Field(..., gt=0)
    # Campo stock. Es obligatorio y valida que sea mayor o igual a cero.
    stock: int = Field(..., ge=0)

# Creación de la clase ProductCreate.
class ProductCreate(ProductBase):
    """
    Clase que hereda de ProductBase.
    Esta clase se va a utilizar en la validación del cuerpo de los POST, para crear un producto.
    """
    pass

# Creación de la clase ProductUpdate.
class ProductUpdate(ProductBase):
    """
    Clase que hereda de ProductBase.
    Esta clase se va a utilizar para validar los datos, antes de modificar un producto.
    """
    pass

# Creación de la clase ProductResponse.
class ProductResponse(ProductBase):
    """
    Clase que hereda de ProductBase.

    """
    # Este campo no necesita validación con Field, porque lo vamos a tener en la base de datos.
    # El id lo vamos a sacar de la tabla producto de la DB.
    # Como es autoincremental, va a ser un valor entero y no vacío.
    id: int

    # Subclase Config dentro de la clase ProductResponse.
    # Es una subclase de Configuración, que le permite a pydantic mapear los valores del eschema desde los objetos.
    class Config:
        """
        Esta subclase Config le va a permitir a la biblioteca de pydantic mapear no solo de un diccionario,
        sino también desde la DB.
        """
        from_attributes = True