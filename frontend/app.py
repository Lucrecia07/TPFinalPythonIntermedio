# Este archivo es para levantar la aplicación.

# Importar customtkinter.
import customtkinter as ctk
# Cargar las configuraciones del sistema.
from frontend.config import WINDOW_TITLE, WINDOW_SIZE, MIN_WINDOW_SIZE, THEME_MODE, COLOR_THEME
# Cargar el menú lateral.
from frontend.components.sidebar import AppSidebar
# Cargar las vistas principales.
from frontend.views.product_view import ProductView
from frontend.views.customer_view import CustomerView
from frontend.views.sale_view import SaleView

# Aplicar los temas globales de la interfaz.
ctk.set_appearance_mode(THEME_MODE)
ctk.set_default_color_theme(COLOR_THEME)

# Definición de la clase MainWindow
class MainWindow(ctk.CTk):
    """
    Clase MainWindow.
    Inicializa la ventana principal.
    Aplica título y límites de redimensionamiento.
    Hereda de CTk.
    """

    # Declaración de la función __init__
    def __init__(self):
        """
        Función de inicialización.
        """
        # Llamar al __init__() de customtkinter.
        super().__init__()
        # Configuración inicial.
        self.title(WINDOW_TITLE)
        self.geometry(WINDOW_SIZE)
        self.minsize(*MIN_WINDOW_SIZE)
        # Configuración del sistema de grilla.
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Traer las sidebars.
        # Crear el menú lateral en la columna 0.
        self.sidebar = AppSidebar(self, on_navigate=self.show_view)
        self.sidebar.grid(row=0, column=0, sticky="nsew")  
        #Crear el contenedor en la columna 1.
        self.content_area = ctk.CTkFrame(self)
        self.content_area.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Diccionario de las vistas.
        self.views = {
            "products": ProductView(self.content_area),
            "customers": CustomerView(self.content_area),
            "sales": SaleView(self.content_area) 
        }

        self.show_view("products") # Por defecto carga la ventana de productos.

    # Definición de la función show_view.    
    def show_view(self, view_name: str):
        """
        Oculta las vistas activas.
        Marca el botón seleccionado en el sidebar.
        Empaqueta la nueva vista y ejecuta su método de recarga de datos si está disponible.
        """
        for view in self.views.values():
            view.pack_forget() # Elegir las vistas.
        self.sidebar.set_active_button(view_name)
        selected_view = self.views.get(view_name)
        if selected_view:
            selected_view.pack(fill="both", expand=True)
            if hasattr(selected_view, "refresh"):
                selected_view.refresh() # Refrescar la información.
            elif hasattr(selected_view, "load_data"):
                selected_view.load_data() # Cargar data.
            elif hasattr(selected_view, "load_customers"):
                selected_view.load_customers() # Cargar customers.