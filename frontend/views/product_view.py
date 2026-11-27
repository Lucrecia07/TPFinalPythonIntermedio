import customtkinter as ctk
from tkinter import messagebox
from typing import Optional, Dict

from frontend.services.product_service import ProductService
from frontend.components.forms import ProductForm
from frontend.components.cards import ProductCard
from frontend.config import COLORS

# Definición de la clase ProductView.
class ProductView(ctk.CTkFrame):
    """
    Vista principal del catálogo de productos.
    Integra el formulario de cración/edición con una lista deslizable de tarjetas de productos,
    sincronizando los cambios con la capa de servicio.
    """

    # Definición de la función __init__
    def __init__(self, master):
        """
        Configura un maquetado en grilla 1:2,
        situando el formulario a la izquierda y 
        la lista deplegable a la derecha.
        """
        super().__init__(master, fg_color="transparent")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)

        # Cargar el panel de formulario.
        self.form = ProductForm(self, on_save=self.handle_save)
        self.form.grid(row=0, column=0, padx=15, sticky="nsew")

        # Cargar el panel de listado.
        self.list_container = ctk.CTkFrame(self, corner_radius=10)
        self.list_container.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        header_frame = ctk.CTkFrame(self.list_container, fg_color="transparent")
        header_frame.pack(fill="x", padx=15, pady=15)

        title = ctk.CTkLabel(header_frame, text="Catálogo de productos", font=ctk.CTkFont(size=20, weight="bold"))
        title.pack(side="left")

        btn_refresh = ctk.CTkButton(header_frame, text="Actualizar", width=90, command=self.load_data)
        btn_refresh.pack(side="right")

        self.scroll_area = ctk.CTkScrollableFrame(self.list_container)
        self.scroll_area.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.load_data()

    # Definición de la función load_data.
    def load_data(self):
        """
        Carga el formulario con la información de los productos.
        Recarga y reconstruye el catálogo consultando ProductService.get_all()  
        """
        for widget in self.scroll_area.winfo_children():
            widget.destroy()

        products, err = ProductService.get_all()

        if err:
            self.form.set_status(err, is_error=True)
            return

        if not products:
            empty_lbl = ctk.CTkLabel(self.scroll_area, text="No hay productos registrados.", text_color=COLORS["muted_text"])
            empty_lbl.pack(pady=20)
            return

        for prod in products:
            card = ProductCard(
                self.scroll_area,
                product=prod,
                on_edit=self.form.populate,
                on_delete=self.handle_delete
            )
            card.pack(fill="x", padx=5, pady=5)

    # Definición de la función handle_save.
    def handle_save(self, prod_id: Optional[int], name: str, price: float, stock: int):
        """
        Alterna entre creación o edición según la presencia de un ID. 
        """
        if price <=0:
            self.form.set_status("El precio debe ser mayor a 0.", is_error=True)
            return

        if stock < 0:
            self.form.set_status("El stock no puede ser negativo.", is_error=True)
            return
        
        if prod_id is None:
            _, err = ProductService.create(name, price, stock)
            success_msg = "Producto agregado correctamente."
        else:
            _, err = ProductService.update(prod_id, name, price, stock)
            success_msg = "Producto actualizado correctamente."

        if err:
            self.form.set_status(err, is_error=True)
            return

        self.form.set_status(success_msg)
        self.form.clear()
        self.load_data()

    # Definición de la función handle_delete.
    def handle_delete(self, product_id: int):
        """
        Elimina un producto según ID.
        """
        confirm = messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar el producto #{product_id}?")
        if not confirm:
            return

        ok, err = ProductService.delete(product_id)
        if not ok:
            self.form.set_status(err or "Error al eliminar el producto.", is_error=True)
            return

        self.form.set_status("Producto eliminado.")
        self.load_data()

    # Definición de la funcion refresh.
    def refresh(self):
        """
        Refresca la lista.
        """
        self.load_data()