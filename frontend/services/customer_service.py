# Importar la librería de peticiones HTTP.
import requests
# Importar tipos estáticos.
from typing import List, Dict, Optional, Tuple

# URL de clientes.
# Establece el endpoint base HTTP para operaciones de clientes.
API_CUSTOMERS_URL = "http://127.0.0.1:8000/customers"

class CustomerService:
    """
    Capa de servicio encargada de gestionar el ciclo de vida y la persistencia de la entidad Clientes
    mediante peticiones HTTP directas hacia el endpoint REST http://127.0.0.1:8000/customers.
    """

    # Definición de la función get_all
    @staticmethod
    def get_all() -> Tuple[Optional[List[Dict]], Optional[str]]:
        """
        Recupera la lista completa de clientes registrados.
        """
        try:
            res = requests.get(f"{API_CUSTOMERS_URL}/", timeout=5)
            if res.status_code == 200:
                return res.json(), None
            return None, res.json().get("detail", "Error cargando clientes.")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}."

    # Definición de la función create.    
    @staticmethod
    def create(name: str, email: str, phone: str) -> Tuple[Optional[Dict], Optional[str]]:
        """
        Envía los datos del nuevo cliente mediante POST.
        """
        try:
            res = requests.post(f"{API_CUSTOMERS_URL}/", json={"name": name, "email": email, "phone": phone}, timeout=5)
            if res.status_code == 201:
                return res.json(), None
            return None, res.json().get("detail", "Error creando cliente.")
        except requests.exceptions.RequestException as e:
            return None, f"Error de red: {e}."

    # Definición de la función delete.
    @staticmethod
    def delete(customer_id: int) -> Tuple[bool, Optional[str]]:
        """
        Elimina un registro de cliente enviando la solicitud DELETE.
        """
        try:
            res = requests.delete(f"{API_CUSTOMERS_URL}/{customer_id}", timeout=5)
            if res.status_code == 200:
                return True, None
            return False, res.json().get("detail", "No se puede eliminar el cliente.")
        except requests.exceptions.RequestException as e:
            return False, f"Error de red: {e}."