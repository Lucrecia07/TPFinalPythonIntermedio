# Importación de las clases de los tres archivos.
from app.views.product_schema import ProductCreate, ProductUpdate, ProductResponse
from app.views.customer_schema import CustomerCreate, CustomerResponse
from app.views.sale_schema import SaleDetailCreate, SaleDetailResponse, SaleCreate, SaleResponse

# Exportación pública de la lista. Permite que las importaciones sean más fáciles de hacer y 
# más fácil de escribir la ruta. 
__all__ = [
    "ProductCreate", "ProductUpdate", "ProductResponse", "CustomerCreate", "CustomerResponse",
    "SaleDetailCreate", "SaleDetailResponse", "SaleCreate", "SaleResponse" 
]