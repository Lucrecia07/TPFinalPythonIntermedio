import customtkinter as ctk
from typing import Callable, Dict
from frontend.config import COLORS

# Definición de la clase ProductCard
class ProductCard(ctk.CTkFrame):
    """
    Componente modular reutilizable diseñado para presentar la información individual
    de un producto (nombre, precio, stock) y proporcionar botones para edición y eliminación
    Hereda de la clase CTkFrame.
    """
    def __init__(
            self,
            master,
            # Almacenar el diccionario del producto. 
            product: Dict,
            # Almacenar callback de edición.
            on_edit: Callable[[Dict], None],
            # Almacenar callback de eliminación
            on_delete: Callable[[int], None]
    ):
        super().__init__(master, corner_radius=8, fg_color=COLORS["bg_card"])
        self.product = product

        # Formatear y desplegar el id, nombre, precio con dos decimales y el stock disponible.
        info_text = f"#{product['id']} {product['name']} | ${product['price']:.2f} | Stock: {product['stock']}"
        self.label = ctk.CTkLabel(self, text=info_text, anchor="w", font=ctk.CTkFont(size=14), text_color=COLORS["text_card"])
        self.label.pack(side="left", padx=15, pady=10, fill="x", expand=True)

        # Instanciar el botón para eliminación, asociando evento lambda con el callback requerido.
        self.btn_delete = ctk.CTkButton(
            self,
            text="Eliminar",
            width=70,
            fg_color=COLORS["danger"],
            hover_color=COLORS["danger_hover"],
            command=lambda: on_delete(product["id"])
        )
        self.btn_delete.pack(side="right", padx=(5, 10), pady=8)

        # Instanciar el botón para edición, asociando evento lambda con el callback requerido.
        self.btn_edit = ctk.CTkButton(
            self,
            text="Editar",
            width=70,
            fg_color=COLORS["info"],
            hover_color=COLORS["info_hover"],
            command=lambda: on_edit(product)
        )
        self.btn_edit.pack(side="right", padx=5, pady=8)