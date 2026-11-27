import customtkinter as ctk
# Para las ventanas emergentes.
from tkinter import messagebox

from frontend.services.sale_service import SaleService
from frontend.services.customer_service import CustomerService
from frontend.services.product_service import ProductService
from frontend.config import COLORS

# Definición de la clase SaleView
class SaleView(ctk.CTkFrame):
    """
    Vista de procesamiento de ventas y punto de venta (POS).
    Administra el estado del carrito de compras en memoria,
    filtra productos con stock disponible 
    y ejecuta la transacción completa enviando la orden al backend.
    """

    # Definición de la función __init__
    def __init__(self, master):
        """
        Declara las estructuras del carrito en memoria
        y construye la interfaz dividida en selección de items (panel izquierdo)
        y resumen del carrito (panel derecho).
        """

        super().__init__(master, fg_color="transparent")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.rowconfigure(0, weight=1)

        # Lista para guardar los diccionarios de los productos agregados al carrito.
        self.cart_items = []
        # Variable para almacenar el ID del cliente.
        self.selected_customer_id = None
        # Variable para guardar el diccionario del producto.
        self.selected_product = None
        # Lista para guardar la referencias a los botones de productos encontrados para poder cambiarle al color al hacer clic.
        self.product_result_buttons = []

        # Columna izquierda: generar venta.
        self.checkout_frame = ctk.CTkFrame(self, corner_radius=10)
        self.checkout_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.checkout_frame, text="Nueva venta", font=ctk.CTkFont(size=18, weight="bold")).pack(padx=20, pady=(20, 15))

        # Buscar cliente por email.
        # Agrupa la caja de texto y el botón
        cust_search_frame = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        cust_search_frame.pack(padx=20, pady=(5, 2), fill="x")

        self.txt_search_cust = ctk.CTkEntry(cust_search_frame, placeholder_text="Email del cliente...")
        self.txt_search_cust.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.txt_search_cust.bind("<Return>", lambda e: self.search_customer()) # Cuando se presiona enter en el Entry de cliente.

        btn_search_cust = ctk.CTkButton(cust_search_frame, text="Buscar", width=75, command=self.search_customer, fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"])
        btn_search_cust.pack(side="right")

        self.lbl_customer_result = ctk.CTkLabel(self.checkout_frame, text="Sin cliente seleccionado.", text_color=COLORS["muted_text"], font=ctk.CTkFont(size=12), anchor="w")
        self.lbl_customer_result.pack(padx=20, pady=(2, 10), fill="x")

        # Buscar producto por palabra clave.
        prod_search_frame = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        prod_search_frame.pack(padx=20, pady=(4, 2), fill="x")

        self.txt_search_prod = ctk.CTkEntry(prod_search_frame, placeholder_text="Buscar producto...")
        self.txt_search_prod.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.txt_search_prod.bind("<Return>", lambda e: self.search_products()) # Cuando se presiona enter en el Entry de producto.

        btn_search_prod = ctk.CTkButton(prod_search_frame, text="Buscar", width=75, command=self.search_products, fg_color=COLORS["primary"], hover_color=COLORS["primary_hover"])
        btn_search_prod.pack(side="right")

        # Para mostrar cuántos productos se encontraron.
        self.lbl_prod_status = ctk.CTkLabel(self.checkout_frame, text="", text_color=COLORS["muted_text"], font=ctk.CTkFont(size=12), anchor="w")
        self.lbl_prod_status.pack(padx=20, pady=(2, 2), fill="x")

        # Contenedor donde aparecerán los botones de productos.
        self.prod_results_frame = ctk.CTkFrame(self.checkout_frame, fg_color="transparent")
        self.prod_results_frame.pack(padx=20, pady=(2, 10), fill="x")
        self._show_empty_product_msg()

        # Entry para escribir cuántas unidades del producto se desea vender.
        self.txt_qty = ctk.CTkEntry(self.checkout_frame, placeholder_text="Cantidad")
        self.txt_qty.pack(padx=20, pady=6, fill="x")

        # Botón para agregar al carrito.
        btn_add = ctk.CTkButton(self.checkout_frame, text="Agregar al carrito", command=self.add_to_cart, fg_color=COLORS["info"], hover_color=COLORS["info_hover"])
        btn_add.pack(padx=20, pady=6, fill="x")

        # Caja de texto donde se listan los productos agregados.
        self.cart_box = ctk.CTkTextbox(self.checkout_frame, height=110, state="disabled")
        self.cart_box.pack(padx=20, pady=6, fill="x")

        # Etiqueta para mostrar la suma total de la venta.
        self.lbl_total = ctk.CTkLabel(self.checkout_frame, text="Total: $0.00", font=ctk.CTkFont(size=16, weight="bold"))
        self.lbl_total.pack(padx=20, pady=6)

        # Botón para confirmar la venta.
        btn_process = ctk.CTkButton(self.checkout_frame, text="Confirmar venta", command=self.process_sale, fg_color=COLORS["success"], hover_color=COLORS["success_hover"])
        btn_process.pack(padx=20, pady=(5, 15), fill="x")

        # Columna derecha: historial y detalles.
        self.history_frame = ctk.CTkFrame(self, corner_radius=10)
        self.history_frame.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        ctk.CTkLabel(self.history_frame, text="Registro de ventas", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=15, pady=15)

        # Área con barra de desplazamiento vertical para listar todas las ventas realizadas.
        self.scroll = ctk.CTkScrollableFrame(self.history_frame)
        self.scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Cargar las ventas existentes.
        self.load_sales_history()

    # Definición de la función _show_empty_product_msg.
    def _show_empty_product_msg(self):
        """
        Mensaje inicial de producto.
        """
        ctk.CTkLabel(
            self.prod_results_frame,
            text="Sin producto seleccionado.",
            text_color=COLORS["muted_text"],
            font=ctk.CTkFont(size=12),
            anchor="w"
        ).pack(fill="x")

    # Definición de la función search_customer
    def search_customer(self):
        """
        Busca un cliente por email exacto.
        """
        # Quitar espacios y pasar a minúsculas.
        email_query = self.txt_search_cust.get().strip().lower()
        if not email_query: # Si está vacío.
            self.selected_customer_id = None
            self.lbl_customer_result.configure(text="Ingrese un email para buscar.", text_color=COLORS["status_err"])
            return

        # Pide todos los clientes a CustomerService.
        customers, err = CustomerService.get_all()
        # En caso de que haya algún error, lo muestra.
        if err: 
            self.lbl_customer_result.configure(text=err, text_color=COLORS["status_err"])
            return

        found = None
        if customers:
            # Recorre la lista comparando emmails.
            for c in customers:
                if (c.get("email") or "").strip().lower() == email_query:
                    found = c
                    break

        if found:
            # Si coincide el email, muestra el ID, nombre y teléfono (si tiene), del cliente.
            self.selected_customer_id = found["id"]
            phone = (found.get("phone") or "").strip()
            phone_str = f" ({phone})" if phone else ""
            self.lbl_customer_result.configure(text=f"✓ Cliente: #{found['id']} {found['name']}{phone_str}", text_color=COLORS["status_ok"])
        else:
            # Si no coincide, limpia el ID a muestra un mensaje.
            self.selected_customer_id = None
            self.lbl_customer_result.configure(text="No se encontró ningún cliente con ese email.", text_color=COLORS["status_err"])

    # Definición de la función _clear_product_results
    def _clear_product_results(self):
        """
        Limpia los elementos visuales de la lista de resultados de productos.
        """
        for widget in self.prod_results_frame.winfo_children():
            widget.destroy()
        # Vacía la lista de productos encontrados.
        self.product_result_buttons.clear()
        # Reinicia select_product.
        self.selected_product = None

    # Definición de la función _select_product
    def _select_product(self, product_dict, clicked_btn):
        """
        Marca el producto elegido de la lista y resalta su fila.
        """
        # Guarda el diccionario del producto.
        self.selected_product = product_dict
        # Recorre los botones de la lista de productos encontrados y setea de color primario el botón elegido y deja transparentes los demás.
        for btn in self.product_result_buttons:
            if btn == clicked_btn:
                btn.configure(fg_color=COLORS["primary"], text_color="white")
            else:
                btn.configure(fg_color="transparent", text_color=("gray10", "gray90"))

    # Definición de la función search_products.
    def search_products(self):
        """
        Busca producto/s cuyo nombre contenga la palabra ingresada
        y crea un botón por cada coincidencia parcial.
        """
        # Guarda la palabra clave parcial ingresada.
        keyword = self.txt_search_prod.get().strip().lower()
        # Si está vacía, muestra un mensaje.
        if not keyword:
            self.lbl_prod_status.configure(text="Ingrese el nombre de un producto para buscar.", text_color=COLORS["status_err"])
            return

        # Limpia resultados anteriores.
        self._clear_product_results()

        # Trae los productos almacenados en la base de datos.
        prods, err = ProductService.get_all()
        if err:
            self.lbl_prod_status.configure(text=err, text_color=COLORS["status_err"])
            self._show_empty_product_msg()
            return

        matches = [
            p for p in (prods or [])
            if keyword in p["name"].lower()
        ]

        # Si no hay productos.
        if not matches:
            self.lbl_prod_status.configure(text="No se encontraron productos.", text_color=COLORS["status_err"])
            self._show_empty_product_msg()
            return

        count = len(matches)
        # Si existen coincidencias, muestra cuántas son y crea un Button por cada producto. 
        msg = "Se encontró 1 producto. Elija uno." if count == 1 else f"Se encontraron {count} productos. Elija uno."
        self.lbl_prod_status.configure(text=msg, text_color=COLORS["status_ok"])

        for p in matches:
            price_fmt = f"{p['price']:g}"
            item_text = f"#{p['id']} {p['name']} (${price_fmt}) [Stock:{p['stock']}]"

            btn_item = ctk.CTkButton(
                self.prod_results_frame,
                text=item_text,
                anchor="w",
                height=26,
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray75", "gray30")
            )
            btn_item.configure(command=lambda prod=p, b=btn_item: self._select_product(prod, b))
            btn_item.pack(fill="x", pady=1)
            self.product_result_buttons.append(btn_item)

    # Definición de la función add_to_cart.
    def add_to_cart(self):
        """
        Valida la cantidad solicitada contra el stock real disponible 
        y agrega el producto al carrito.
        """

        qty_str = self.txt_qty.get().strip()

        # Verifica que haya un producto seleccionado.
        if self.selected_product is None:
            messagebox.showwarning("Atención", "Primero busque y seleccione un producto de la lista.")
            return

        # Verifica que la cantidad sea un entero positivo.
        if not qty_str.isdigit():
            messagebox.showwarning("Atención", "Ingrese una cantidad válida.")
            return
        qty = int(qty_str)
        if qty <= 0:
            messagebox.showwarning("Atención", "Ingrese una cantidad mayor a cero.")
            return
        
        prod_info = self.selected_product
        # Validar stock disponible considerando lo que ya está en el carrito.
        en_carrito = sum(i["quantity"] for i in self.cart_items if i["product_id"] == prod_info["id"])
        if qty + en_carrito > prod_info["stock"]:
            messagebox.showwarning("Stock insuficiente", f"Solo hay {prod_info["stock"]} unidades disponibles.")
            return
        # Si alcanza el stock, agrega el diccionario a self.cart.items.
        subtotal = prod_info["price"] * qty
        self.cart_items.append({
            "product_id": prod_info["id"],
            "name": prod_info["name"],
            "quantity": qty,
            "price": prod_info["price"],
            "subtotal": subtotal
        })
        # Actualiza la vista del carrito.
        self.update_cart_display()
        # Limpia el campo de cantidad.
        self.txt_qty.delete(0, "end")

    # Definición de la función update_cart_display.
    def update_cart_display(self):
        """
        Recalcula subtotales y suma total acumulada
        utilizando la vista del carrito.
        """
        # Borra el contenido de self.cart_box.
        self.cart_box.configure(state="normal")
        self.cart_box.delete("1.0", "end")
        total = 0.0
        # Recorre la lista de productos agragados al carrito, 
        # escribiendo línea por línea (nombre x cantidad = $subtotal) 
        # y va sumando los subtotales a total.
        for item in self.cart_items:
            self.cart_box.insert("end", f"{item['name']} x {item['quantity']} = ${item["subtotal"]:.2f}\n")
            total += item["subtotal"]
        self.cart_box.configure(state="disabled")
        # Actualiza self.lbl_total.
        self.lbl_total.configure(text=f"Total: ${total:.2f}")

    # Definición de la función process_sale.
    def process_sale(self):
        """
        Procesa la venta con el cliente buscado y los items del carrito.
        """

        # Comprobar que haya un cliente seleccionado y al menos un item en el carrito.
        if self.selected_customer_id is None or not self.cart_items:
            messagebox.showwarning("Atención", "Debe buscar y seleccionar un cliente y tener producto/s en el carrito.")
            return

        # Arma items_payload con el formato para backend.
        items_payload = [{"product_id": i["product_id"], "quantity": i["quantity"]} for i in self.cart_items]

        # Llama a SaleService.create_sale().
        # Si falla, muestra el error y detiene el proceso.
        ok, err = SaleService.create_sale(self.selected_customer_id, items_payload)
        if not ok:
            messagebox.showwarning("Error", err)
            return
        
        messagebox.showinfo("Éxito", "Venta procesada con éxito.")

        # Limpiar estado completo tras confirmar venta.
        self.cart_items.clear()
        self.update_cart_display()

        self.selected_customer_id = None
        self.txt_search_cust.delete(0, "end")
        self.lbl_customer_result.configure(text="Sin cliente seleccionado.", text_color=COLORS["muted_text"])

        self.txt_search_prod.delete(0, "end")
        self.lbl_prod_status.configure(text="")
        self._clear_product_results()
        self._show_empty_product_msg()

        self.load_sales_history()

    # Definición de la función load_sales_history.
    def load_sales_history(self):
        """
        Carga el historial de ventas.
        """
        # Limpia el panel derecho.
        for w  in self.scroll.winfo_children():
            w.destroy()

        # Consulta todas las ventas almacenadas.
        sales, _ = SaleService.get_all()
        if not sales:
            return

        # Crea una tarjeta por cada venta registrada con dos etiquetas:
        # La primera con los datos generales de la venta (ID, cliente, fecha, total)
        # La segunda etiqueta muestra el detalle de productos comprados.
        for s in sales:
            card = ctk.CTkFrame(self.scroll, corner_radius=8, fg_color=COLORS["bg_card"])
            card.pack(fill="x", padx=5, pady=5)

            ctk.CTkLabel(card, text=f"Venta #{s['id']} | Cliente: {s['customer_name']} | Fecha: {s['date']} | Total: ${s['total']:.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color=COLORS["text_card"]).pack(anchor="w", padx=10, pady=(8, 4))

            details_text = " | ".join([f"{item['product_name']} (x{item['quantity']} a ${item['unit_price']:.2f})" for item in s["items"]])
            ctk.CTkLabel(card, text=f"Detalle: {details_text}", text_color=COLORS["muted_text"], font=ctk.CTkFont(size=12)).pack(anchor="w", padx=10, pady=(0, 8))

    # Definición de la función refresh.
    def refresh(self):
        """
        Actualiza todos los datos de la vista al enfocarla.
        """
        self.load_sales_history()