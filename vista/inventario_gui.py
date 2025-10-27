import customtkinter as ctk
from tkinter import messagebox, ttk  # Necesitamos ttk para el Treeview


class InventarioFrame(ctk.CTkFrame):
    """
    Frame dedicado a la reportería y búsqueda de productos.
    """

    def __init__(self, master, controlador):
        super().__init__(master, fg_color="#9ef0fd")
        self.controlador = controlador
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Frame principal
        self.main_frame = ctk.CTkFrame(self, fg_color="#9ef0fd")
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)

        # Título
        ctk.CTkLabel(self.main_frame, text="PRODUCTOS", font=ctk.CTkFont(size=24, weight="bold")).grid(row=0, column=0,
                                                                                                       columnspan=5,
                                                                                                       pady=(0, 20))

        self.entradas = {}

        # === Widgets de Búsqueda ===

        # Fila 1
        ctk.CTkLabel(self.main_frame, text="CÓDIGO", anchor="w").grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        entrada_codigo = ctk.CTkEntry(self.main_frame)
        entrada_codigo.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        self.entradas['codigo'] = entrada_codigo

        ctk.CTkLabel(self.main_frame, text="FECHA", anchor="w").grid(row=1, column=3, padx=10, pady=5, sticky="ew")
        entrada_fecha = ctk.CTkEntry(self.main_frame, placeholder_text="YYYY-MM-DD")
        entrada_fecha.grid(row=1, column=4, padx=10, pady=5, sticky="ew")
        self.entradas['fecha'] = entrada_fecha

        # Fila 2
        ctk.CTkLabel(self.main_frame, text="DESCRIPCION", anchor="w").grid(row=2, column=0, padx=10, pady=5,
                                                                           sticky="ew")
        entrada_descripcion = ctk.CTkEntry(self.main_frame)
        entrada_descripcion.grid(row=2, column=1, columnspan=4, padx=10, pady=5, sticky="ew")
        self.entradas['descripcion'] = entrada_descripcion

        # Fila 3: Botones
        btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        btn_frame.grid(row=3, column=0, columnspan=5, pady=(20, 10))

        ctk.CTkButton(btn_frame, text="BUSCAR", fg_color="blue", hover_color="#2980B9",
                      command=self._buscar_productos).pack(side="left", padx=10)

        ctk.CTkButton(btn_frame, text="LIMPIAR", fg_color="orange", hover_color="#D35400",
                      command=self._limpiar_campos).pack(side="left", padx=10)

        # Requisito: CANCELAR debe volver al menú principal
        ctk.CTkButton(btn_frame, text="CANCELAR", fg_color="gray", hover_color="#7F8C8D",
                      command=lambda: self.controlador.mostrar_menu_principal()).pack(side="left", padx=10)
        # ^ NOTA: He cambiado la llamada a self.controlador.mostrar_menu_principal() para ser más limpio.

        # === Configuración del Treeview para resultados ===
        self._configurar_treeview()
        self._cargar_datos_treeview()  # Carga inicial: Listar todos los registros

    def _limpiar_campos(self):
        """Limpia los campos de búsqueda y recarga la tabla."""
        for entrada in self.entradas.values():
            entrada.delete(0, 'end')
        self._cargar_datos_treeview()  # Recarga la tabla con todos los productos

    def _obtener_datos_busqueda(self):
        """Recoge los datos de búsqueda de los campos."""
        datos = {key: entry.get().strip() for key, entry in self.entradas.items()}
        return datos

    def _buscar_productos(self):
        """Llama al controlador para buscar productos con los criterios ingresados."""
        criterios = self._obtener_datos_busqueda()

        # Requisito: Listar todos los registros si no hay criterios
        if not any(criterios.values()):
            productos = self.controlador.obtener_datos_para_tabla()  # Llama a la función de tuplas
        else:
            # La función de búsqueda del modelo ya devuelve una lista de diccionarios,
            # pero necesitamos que devuelva tuplas para la tabla.
            # NOTA: Para mantener la consistencia con el Treeview, esta parte puede requerir
            # una adaptación adicional en el Modelo para que busque y devuelva tuplas.
            # Por ahora, usamos el que devuelve diccionarios, lo que puede causar un error
            # si la tabla espera tuplas y la búsqueda devuelve diccionarios.
            productos_dicc = self.controlador.buscar_productos(
                codigo=criterios.get('codigo'),
                descripcion=criterios.get('descripcion'),
                fecha=criterios.get('fecha')
            )

            # --- CONVERSIÓN RÁPIDA (HACK TEMPORAL) ---
            # Para evitar un TypeError inmediato si buscar_productos devuelve diccionarios.
            # Esto debe ser corregido en el modelo si es necesario.
            productos = []
            for d in productos_dicc:
                productos.append((
                    d.get('id_producto'), d.get('codigo'), d.get('descripcion'), d.get('unidad'),
                    d.get('presentacion'), d.get('precio'), d.get('estado'), d.get('fecha'), d.get('cantidad')
                ))

        if productos:
            messagebox.showinfo("Búsqueda",
                                f"Se encontraron {len(productos)} productos que coinciden con los criterios.")
        else:
            messagebox.showinfo("Búsqueda", "No se encontraron productos.")

        self._cargar_datos_treeview(productos)

    def _configurar_treeview(self):
        """Crea y configura el widget Treeview para listar productos."""

        # Columnas a mostrar en el reporte, según el modelo de reportería
        columnas = ("codigo", "descripcion", "unidad", "presentacion", "precio", "estado", "fecha","cantidad")  # 7 COLUMNAS

        tree_frame = ctk.CTkFrame(self.main_frame, fg_color="#F0F0F0", border_width=1)
        # Posicionar la tabla debajo de los botones
        tree_frame.grid(row=4, column=0, columnspan=5, padx=10, pady=(20, 10), sticky="ew")
        tree_frame.grid_columnconfigure(0, weight=1)

        self.tree = ttk.Treeview(tree_frame, columns=columnas, show='headings', height=10)

        # Configurar encabezados
        headings = {"codigo": "CÓDIGO", "descripcion": "DESCRIPCION", "unidad": "UNIDAD MEDIDA",
                    "presentacion": "PRESENTACION", "precio": "PRECIO", "estado": "ESTADO",
                    "fecha": "FECHA", "cantidad": "CANTIDAD"}  # Añadimos 'estado' aquí

        for col in columnas:
            self.tree.heading(col, text=headings.get(col, col.upper()))
            if col in ("descripcion", "presentacion"):
                self.tree.column(col, width=120)
            elif col in ("codigo", "cantidad", "precio"):
                self.tree.column(col, width=80, anchor="center")
            else:
                self.tree.column(col, width=100, anchor="center")

        self.tree.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # Scrollbar vertical
        vscroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        vscroll.grid(row=0, column=1, sticky="ns")
        self.tree.configure(yscrollcommand=vscroll.set)

    def _cargar_datos_treeview(self, productos=None):
        """Carga los productos en el Treeview. Si no se dan productos, lista todos."""

        # 1. Limpiar datos antiguos
        for item in self.tree.get_children():
            self.tree.delete(item)

        if productos is None:
            # Si no se pasan productos (ej. al limpiar o iniciar), lista todos
            # Obtenemos los productos en formato de TUPLA del controlador
            productos = self.controlador.obtener_datos_para_tabla()

        # 2. Insertar datos
        # Mapeamos los índices de la tupla (producto[i]) al orden de las 7 columnas del Treeview.
        # Recordatorio del orden de tu SELECT: (..., 5:precio, 6:estado, 7:fecha, 8:cantidad)

        for producto in productos:
            self.tree.insert(
                '',
                'end',
                values=(
                    producto[1],  # [1] CÓDIGO
                    producto[2],  # [2] DESCRIPCIÓN
                    producto[3],  # [3] UNIDAD
                    producto[4],  # [4] PRESENTACION
                    producto[5],  # [5] PRECIO
                    producto[6],  # [6] ESTADO
                    producto[7],  # [7] FECHA
                    producto[8],  # [8] CANTIDAD
                )
            )