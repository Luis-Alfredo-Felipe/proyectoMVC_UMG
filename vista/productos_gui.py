import customtkinter as ctk
from tkinter import messagebox, simpledialog
from tkinter import ttk
import tkinter as tk
import datetime
import re


class ProductosFrame(ctk.CTkFrame):

    def __init__(self, master, controlador):
        super().__init__(master, fg_color="#9ef0fd")  # Color del fondo del diseño
        self.controlador = controlador
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ⚠️ CLAVE PARA MODIFICAR/ELIMINAR: Almacena la clave primaria (ID_PRODUCTO) del elemento seleccionado.
        self.producto_id = None

        # 1. Configurar widgets de campos y botones
        self._configurar_widgets_formulario()

        # 2. Configurar el Treeview (tabla)
        self._configurar_treeview()
        # NOTA: La configuración de encabezados y columnas se hace dentro de _configurar_treeview

        # 3. Llenar la tabla al iniciar la vista
        self.cargar_productos_en_tabla()

    def _configurar_widgets_formulario(self):
        """Configura los campos de entrada y los botones."""
        self.main_frame = ctk.CTkFrame(self, fg_color="#9ef0fd")
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        ctk.CTkLabel(self.main_frame, text="PRODUCTOS", font=("Arial Black", 24), text_color="#070261").grid(row=0,
                                                                                                             column=0,
                                                                                                             columnspan=5,
                                                                                                             pady=(10,
                                                                                                                   30))
        # Widgets de Entrada y sus Variables
        self.campos = [
            ("CÓDIGO", "codigo", 'int'),
            ("DESCRIPCIÓN", "descripcion", 'text'),
            ("UNIDAD DE MEDIDA", "unidad_medida", 'text'),
            ("PRESENTACIÓN", "presentacion", 'text'),
            ("PRECIO", "precio", 'float'),
            ("ESTADO", "estado", 'text'),
            ("FECHA (YYYY-MM-DD)", "fecha_vencimiento", 'date'),
            ("CANTIDAD", "cantidad", 'int')
        ]

        self.entradas = {}  # Diccionario para almacenar las referencias a los ctk.CTkEntry

        for i, (label, key, dtype) in enumerate(self.campos):
            ctk.CTkLabel(self.main_frame, text=label, text_color="#070261").grid(row=i + 1, column=0, padx=10, pady=10,
                                                                                 sticky="w")

            entrada = ctk.CTkEntry(self.main_frame, width=250)
            entrada.grid(row=i + 1, column=1, columnspan=4, padx=10, pady=10, sticky="ew")
            self.entradas[key] = entrada

            # Evento para la Búsqueda Rápida del Código (Mantenido)
            if key == 'codigo':
                entrada.bind('<KeyRelease>', self._buscar_coincidencia_codigo)

        # Botones CRUD
        btn_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        btn_frame.grid(row=len(self.campos) + 2, column=0, columnspan=5, pady=(30, 10))

        ctk.CTkButton(btn_frame, text="AGREGAR", fg_color="green", hover_color="#27AE60",
                      command=self._agregar_producto).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="MODIFICAR", fg_color="orange", hover_color="#D35400",
                      command=self._modificar_producto).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="ELIMINAR", fg_color="red", hover_color="#C0392B",
                      command=self._eliminar_producto).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="LIMPIAR", fg_color="yellow", hover_color="#F39C12", text_color="black",
                      command=lambda: self._limpiar_campos(recargar_tabla=True)).pack(side="left", padx=10)

        ctk.CTkButton(self.main_frame, text="REGRESAR AL MENÚ", fg_color="#34495E",
                      command=self._regresar_menu).grid(row=len(self.campos) + 3, column=0, columnspan=5, pady=(10, 20))

    # --- LÓGICA DE LA TABLA (TREEVIEW) ---

    def _configurar_treeview(self):
        """Crea y configura el widget Treeview (tabla de listado) con Scrollbar."""

        # Columnas que serán visibles en la tabla
        columnas = ("codigo", "descripcion", "precio", "cantidad", "estado", "fecha_vencimiento")

        # 1. Crear un Frame Contenedor para la tabla y la barra de desplazamiento
        # Usamos CTkFrame para mantener el estilo, pero el Treeview es de ttk
        tree_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        # Colocamos el frame contenedor donde estaba la tabla anteriormente
        tree_frame.grid(row=len(self.campos) + 4, column=0, columnspan=5, pady=(20, 10), padx=10, sticky="ew")

        # 2. Configurar el Scrollbar Vertical
        scrollbar_v = ttk.Scrollbar(tree_frame, orient="vertical")

        # 3. Crear el Treeview
        self.tree = ttk.Treeview(
            tree_frame,  # Colocamos el Treeview dentro del nuevo frame
            columns=columnas,
            show='headings',
            yscrollcommand=scrollbar_v.set  # Conectar el Treeview a la barra
        )

        # 4. Conectar la barra al Treeview
        scrollbar_v.config(command=self.tree.yview)

        # Colocar la barra de desplazamiento a la derecha del Treeview
        scrollbar_v.pack(side="right", fill="y")
        # Colocar el Treeview a la izquierda y llenando el espacio restante
        self.tree.pack(side="left", fill="both", expand=True)

        # Configuramos la columna ID (oculta) usando el identificador especial #0
        self.tree.column("#0", width=0, stretch=tk.NO)

        # 5. Configurar encabezados de las columnas VISIBLES (Sin cambios)
        self.tree.heading("codigo", text="CÓDIGO")
        self.tree.column("codigo", width=80, anchor='center')

        self.tree.heading("descripcion", text="DESCRIPCIÓN")
        self.tree.column("descripcion", width=150)

        self.tree.heading("precio", text="PRECIO")
        self.tree.column("precio", width=70, anchor='e')

        self.tree.heading("cantidad", text="CANTIDAD")
        self.tree.column("cantidad", width=80, anchor='center')

        self.tree.heading("estado", text="ESTADO")
        self.tree.column("estado", width=80, anchor='center')

        self.tree.heading("fecha_vencimiento", text="FECHA VENC.")
        self.tree.column("fecha_vencimiento", width=100, anchor='center')

        # Conectar el evento de DOBLE CLIC
        self.tree.bind("<Double-1>", self.seleccionar_producto)

    def cargar_productos_en_tabla(self):
        """Llama al controlador, limpia la tabla y la rellena con los datos."""

        # 1. Limpiar datos existentes
        for i in self.tree.get_children():
            self.tree.delete(i)

        # 2. Obtener datos del controlador
        # El SELECT de tu modelo devuelve:
        # (0:id, 1:codigo, 2:descripcion, 3:unidad, 4:presentacion, 5:precio, 6:estado, 7:fecha, 8:cantidad)
        productos = self.controlador.obtener_datos_para_tabla()

        # 3. Insertar cada producto
        for producto in productos:
            # ⚠️ CORRECCIÓN: Mapeamos los índices de la tupla (producto[i]) al orden de las columnas VISIBLES.
            self.tree.insert('', 'end',
                             iid=producto[0],  # El ID_PRODUCTO va al identificador interno del ítem (iid)
                             values=(
                                 producto[1],  # CÓDIGO (Visita 1)
                                 producto[2],  # DESCRIPCIÓN (Visita 2)
                                 producto[5],  # PRECIO (Tu tabla lo pide aquí, índice 5 de la tupla)
                                 producto[8],  # CANTIDAD (Tu tabla lo pide aquí, índice 8 de la tupla)
                                 producto[6],  # ESTADO (Tu tabla lo pide aquí, índice 6 de la tupla)
                                 producto[7]  # FECHA VENC. (Tu tabla lo pide aquí, índice 7 de la tupla)
                             )
                             )

    # vista/productos_gui.py (Dentro de la clase ProductosFrame)

    def seleccionar_producto(self, event):
        """
        Obtiene los datos de la fila seleccionada y los inyecta en los campos de entrada.
        """
        try:
            # 1. Obtener la fila seleccionada
            item = self.tree.selection()[0]
        except IndexError:
            return  # No hay fila seleccionada

        # ⚠️ CORRECCIÓN CLAVE AQUÍ: Usamos 'item' directamente.
        # El item seleccionado (item) es el 'iid' que se insertó.
        producto_id_str = item

        if not producto_id_str:
            messagebox.showerror("Error", "No se pudo obtener el ID del producto seleccionado.")
            return

        # Convertimos el ID (que es el iid insertado) a entero
        self.producto_id = int(producto_id_str)

        # ⚠️ MEJOR PRÁCTICA: Pedir el registro COMPLETO al controlador usando el ID
        registro_completo = self.controlador.obtener_producto_por_id(self.producto_id)

        if not registro_completo or len(registro_completo) < 9:
            messagebox.showerror("Error", "Error al obtener el registro completo.")
            return

        valores = registro_completo  # Esto es la tupla: (0:id, 1:codigo, 2:desc, 3:unidad, 4:pres, 5:precio, 6:estado, 7:fecha, 8:cantidad)

        self._limpiar_campos(recargar_tabla=False)  # No recargar tabla aquí

        # --- INYECTAR VALORES EN LOS CAMPOS (Mapeo de índices) ---
        # ... (El resto de la lógica de inyección de campos permanece igual) ...

        # [1] -> CÓDIGO
        self.entradas['codigo'].insert(0, valores[1])

        # [2] -> DESCRIPCION
        self.entradas['descripcion'].insert(0, valores[2])

        # [3] -> UNIDAD DE MEDIDA
        self.entradas['unidad_medida'].insert(0, valores[3])

        # [4] -> PRESENTACION
        self.entradas['presentacion'].insert(0, valores[4])

        # [5] -> PRECIO (Según tu SELECT)
        self.entradas['precio'].insert(0, valores[5])

        # [6] -> ESTADO (Según tu SELECT)
        self.entradas['estado'].insert(0, valores[6])

        # [7] -> FECHA (Según tu SELECT)
        self.entradas['fecha_vencimiento'].insert(0, valores[7])

        # [8] -> CANTIDAD (Según tu SELECT)
        self.entradas['cantidad'].insert(0, valores[8])

    def _limpiar_campos(self, recargar_tabla=True):
        for entrada in self.entradas.values():
            entrada.delete(0, 'end')

        # ⚠️ CLAVE: Solo reiniciar el ID si se llama desde el botón "LIMPIAR"
        # El botón LIMPIAR llama a esta función sin parámetros o con (True)
        # seleccionar_producto la llama con (False)
        if recargar_tabla:
            self.producto_id = None
            messagebox.showinfo("CRUD", "Campos limpiados.")  # El mensaje solo va al limpiar

        # Actualizar la tabla para que se refresque
        if recargar_tabla:
            self.cargar_productos_en_tabla()

    def _obtener_datos_formulario(self):
        datos = {k: v.get() for k, v in self.entradas.items()}

        for key in datos:
            if isinstance(datos[key], str):
                datos[key] = datos[key].strip()
        return datos

    def _modificar_producto(self):
        # ⚠️ Verificación CLAVE
        if self.producto_id is None:
            messagebox.showerror("Error",
                                 "Debe seleccionar un producto de la tabla (doble clic) para modificar.")
            return

        datos = self._obtener_datos_formulario()
        if not self._validar_entradas(datos):
            return

        # ⚠️ El controlador ahora debe usar self.producto_id
        if self.controlador.modificar_producto(self.producto_id, datos):
            messagebox.showinfo("CRUD", "Producto modificado con éxito.")
            self._limpiar_campos()
        else:
            messagebox.showerror("CRUD", "Error al intentar modificar el producto.")

    def _eliminar_producto(self):
        # ⚠️ Verificación CLAVE
        if self.producto_id is None:
            messagebox.showerror("Error",
                                 "Debe seleccionar un producto de la tabla (doble clic) para eliminar.")
            return

        confirmar = messagebox.askyesno("Confirmar Eliminación",
                                        f"¿Está seguro de que desea eliminar el producto con ID {self.producto_id}?")

        if confirmar:
            if self.controlador.eliminar_producto(self.producto_id):
                messagebox.showinfo("CRUD", "Producto eliminado con éxito.")
                self._limpiar_campos()
            else:
                messagebox.showerror("CRUD", "Error al intentar eliminar el producto.")

    def _validar_entradas(self, datos):
        try:
            datos['codigo'] = int(datos['codigo'])
            datos['cantidad'] = int(datos['cantidad'])
        except ValueError:
            messagebox.showerror("Error de Validación", "Código y Cantidad deben ser números enteros.")
            return False

        try:
            datos['precio'] = float(datos['precio'])
        except ValueError:
            messagebox.showerror("Error de Validación", "Precio debe ser un número decimal.")
            return False

        patron_texto = r"^[a-zA-Z\sáéíóúÁÉÍÓÚñÑ]*$"

        for campo in ['descripcion', 'unidad_medida', 'presentacion', 'estado']:
            if not re.fullmatch(patron_texto, str(datos[campo])):
                messagebox.showerror("Error de Validación",
                                     f"El campo '{campo.upper()}' solo puede contener letras y espacios.")
                return False

        try:
            # Aseguramos que la fecha tenga el formato YYYY-MM-DD
            if len(datos['fecha_vencimiento']) != 10: raise ValueError
            datetime.date.fromisoformat(datos['fecha_vencimiento'])
        except ValueError:
            messagebox.showerror("Error de Validación", "El formato de Fecha debe ser AAAA-MM-DD (Ej: 2025-10-01).")
            return False

        return True

    def _agregar_producto(self):

        datos = self._obtener_datos_formulario()

        if not self._validar_entradas(datos):
            return

        if self.controlador.registrar_producto(datos):
            messagebox.showinfo("CRUD", "Producto agregado con éxito.")
            self._limpiar_campos()
        else:
            messagebox.showerror("CRUD", "Error al intentar agregar el producto.")

    def _regresar_menu(self):
        self.controlador.mostrar_menu_principal()

    def _buscar_coincidencia_codigo(self, event):
        # Función para compatibilidad. Se recomienda desactivar o eliminar este evento.
        pass

    def _cargar_datos_producto(self, producto):
        # Función auxiliar no usada con la nueva lógica, mantenida por compatibilidad.
        self._limpiar_campos(recargar_tabla=False)
        self.producto_id = producto.get('id_producto')

        for key, entrada in self.entradas.items():
            if key in producto:
                entrada.insert(0, str(producto[key]))