# Importar la librería de peticiones HTTP.
import requests
# Importar tipos estáticos.
from typing import List, Dict, Optional, Tuple

# URL de ventas.
# Establece el endpoint base HTTP para operaciones de ventas.
API_SALES_URL = "http://127.0.0.1:8000/sales"

class SaleService:

    # Definición de la función get_all
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        """
        Recupera la lista completa de ventas registradas.
        """
        try:
            res = requests.get(f"{API_SALES_URL}/", timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Error cargando ventas.")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}."

    # Definición de la función create_all    
    @staticmethod
    def create_sale(customer_id: int, items: List[Dict]) -> Tuple[bool, Optional[str]]:
        """
        Envía el paquete transaccional al backend mediante POST
        y retorna una tupla indicando éxito o el mensaje de error. 
        """
        try:
            payload = {"customer_id": customer_id, "items": items}
            res = requests.post(f"{API_SALES_URL}/", json=payload, timeout=5)
            if res.status_code == 201:
                return True, None
            return False, res.json().get("detail", "Error el procesar la venta.")
        except requests.exceptions.RequestException as e:
            return False, f"Error de red: {e}."