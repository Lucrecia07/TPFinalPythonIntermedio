# Encargada de interactuar directamente con la API.
# Hacer las solicitudes del GET, POST, PUT y DELETE.

# Importar la librería de peticiones HTTP.
import requests
# Importar tipos estáticos.
from typing import Dict, List, Tuple, Optional, Any
# Importar la constante de URL de Productos.
from frontend.config import API_BASE_URL

# Definición de la clase ProductApiService.
class ProductApiService:
    """
    Clase encargada de la comunicación HTTP directa con el backend REST de Productos.
    Encapsula las solicitudes de GET, POST, PUT y DELETE capturando excepciones de red,
    para evitar caídas en la interfaz.
    """

    # Definición de la función get_all_products.
    @staticmethod
    def get_all_products() -> Tuple[Optional[List[Dict]], Optional[str]]:
        """
        Realiza una petición GET para obtener el listado completo de productos,
        retornando una lista vacía ante fallos de conexión.
        """
        try:
            res = requests.get(API_BASE_URL, timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, f"Error {res.status_code}: No se pudo obtener la lista."
        except requests.exceptions.RequestException as e:
            return None, f"Fallo de conexión con la API: {e}."

    # Definición de la función create_product.
    @staticmethod
    def create_product(data: Dict) -> Tuple[Optional[Dict], Optional[str]]:
        """
        Envía los datos del nuevo producto mediante POST,
        esperando una respuesta HTTP 201.
        """
        try:
            res = requests.post(f"{API_BASE_URL}/", timeout=5)
            if res.status_code == 201:
                return res.json(), None
            return None, f"Error {res.status_code}: No se pudo crear el producto."
        except requests.exceptions.RequestException as e:
            return None, f"Fallo de la conexión: {e}."

    # Definición de la función update_product.
    @staticmethod
    def update_produt(product_id: int, data: Dict) -> Tuple[Optional[Dict], Optional[str]]:
        """
        Emite una actualización PUT al endpoint específico por ID del producto.
        """
        try:
            res = requests.put(f"{API_BASE_URL}/{product_id}", json=data, timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, f"Error {res.status_code}: No se pudo actualizar el producto."
        except requests.exceptions.RequestException as e:
            return None, f"Fallo de conexión: {e}."

    # Definición de la función delete_product.
    @staticmethod
    def delete_product(product_id: int) -> Tuple[bool, Optional[str]]:
        """
        Ejecuta una solicitud DELETE al backend validando respuesta 200.
        """
        try:
            res = requests.delete(f"{API_BASE_URL}/{product_id}", timeout=5)
            if res.status_code == 200:
                return True, None
            return False, f"Error {res.status_code}: No se pudo eliminar el producto."
        except requests.exceptions.RequestException as e:
            return False, f"Fallo de conexión: {e}."