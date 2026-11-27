import customtkinter as ctk 
from frontend.config import COLORS

# Definición de la clase AppSidebar
class AppSidebar(ctk.CTkFrame): 
    """
    Componente visual de menú lateral (Sidebar) que provee los botones de navegación
    entre módulos (Productos, Clientes, Ventas) y gestiona el resaltado visual
    del botón activo.
    Hereda de la clase CTkFrame.
    """

    # Definición de la función __init__
    def __init__(self, master, on_navigate):
        """
        Hereda de la clase CTFrame.
        Inicializa el componente visual de menú lateral.
        """
        # Hereda de la clase CTFrame 
        super().__init__(master, width=200, corner_radius=0) 
        # Registra la función callback de navegación on_navigate
        self.on_navigate = on_navigate 
        self.buttons = {} 
        # Construcción del encabezado principal del menú lateral.
        title_label = ctk.CTkLabel(self, text="Menú", font=ctk.CTkFont(size=20, weight="bold")) 
        title_label.pack(padx=20, pady=(20, 10)) 
        nav_items = [("Productos", "products"), ("Clientes", "customers"), ("Ventas", "sales")] 

        # Generación dinámica de los botones asociando funciones lambda 
        # para invocar al callback de cambio de vista.
        for text, key in nav_items: 
            btn = ctk.CTkButton( 
            self, 
            text=text, 
            fg_color="transparent", 
            text_color=("gray10", "gray90"), 
            hover_color=("gray70", "gray30"), 
            anchor="w", 
            command=lambda k=key: self.on_navigate(k) 
                    ) 
            btn.pack(fill="x", padx=10, pady=5) 
            self.buttons[key] = btn 

        # Interruptor para cambiar el tema.
        self.theme_switch = ctk.CTkSwitch(self, text="", command=self._toogle_theme)
        self.theme_switch.pack(side="bottom", padx=20, pady=20, anchor="w")
        # Sincronización del modo inicial con el tema del S.O.
        if ctk.get_appearance_mode() == "Dark":
            self.theme_switch.select()
            self.theme_switch.configure(text="Modo oscuro")
        else:
            self.theme_switch.deselect()
            self.theme_switch.configure(text="Modo claro")

    def _toogle_theme(self):
        """
        Alterna la API entre modo claro y oscuro.
        """
        if self.theme_switch.get() == 1:
            ctk.set_appearance_mode("Dark")
            self.theme_switch.configure(text="Modo oscuro")
        else:
            ctk.set_appearance_mode("Light")
            self.theme_switch.configure(text="Modo claro")

    # Definición de la función set_active_button
    def set_active_button(self, view_name: str): 
        """
        Recorre los botones del sidebar aplicando el color primario al activo
        y transparente a los demás.
        """
        for key, btn in self.buttons.items(): 
            if key == view_name: 
                btn.configure(fg_color=COLORS["primary"], text_color="white") 
            else: 
                btn.configure(fg_color="transparent", text_color=("gray10", "gray90")) 