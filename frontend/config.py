# Este archivo permite poner los estilos en un solo lugar.
# Configuración base para el proyecto.

API_BASE_URL = "http://127.0.0.1:8000/products" # URL base.
WINDOW_TITLE = "Gestión de Inventario." # Título de la ventana.
WINDOW_SIZE = "950x600" # Dimensión inicial de la ventana.
MIN_WINDOW_SIZE = (800, 500) # Dimensiones mínimas permitidas.
THEME_MODE = "System" # Configuración visual adaptable al S.O.
#THEME_MODE = "Light"
#THEME_MODE = "Dark"
COLOR_THEME = "dark-blue" # Paleta base.
# Configuración de colores para los elementos.
COLORS = { 
    "bg_card": ("#e2e8f0", "#1e293b"), # "#1e293b", 
    "primary": "#3b82f6", 
    "primary_hover": "#2563eb", # Arriba de un botón.
    "success": "#10b981", 
    "success_hover": "#059669", 
    "danger": "#ef4444", 
    "danger_hover": "#dc2626", 
    "info": "#06b6d4", 
    "info_hover": "#0891b2", 
    "cancel": "#64748b", 
    "cancel_hover": "#475569", 
    "status_ok": "#10b981", 
    "status_err": "#ef4444", 
    "muted_text": "#94a3b8",
    "text_card": ("#0f172a", "#f8fafc") # "#f8fafc" 
}