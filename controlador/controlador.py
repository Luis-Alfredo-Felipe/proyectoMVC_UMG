import customtkinter as ctk
from tkinter import messagebox
from modelo.modelo import Modelo
from vista.vista import VistaPrincipal
from vista.login import LoginFrame
from vista.menu_principal_gui import MenuPrincipal
from vista.productos_gui import ProductosFrame
from vista.inventario_gui import InventarioFrame


class AplicacionControlador:

    def __init__(self, modelo: Modelo):
        self.modelo = modelo
        self.vista = VistaPrincipal()

        # Primero inicializamos todos los frames (MenuPrincipalFrame debe ir primero)

        # 🚀 1. AÑADIR LA INICIALIZACIÓN DEL MENÚ PRINCIPAL
        # Asegúrate de que 'MenuPrincipalFrame' está importado correctamente al inicio del archivo
        self.vista.frames["MenuPrincipalFrame"] = MenuPrincipal(
            master=self.vista.container,
            controlador=self
        )

        # 2. Frames de Operaciones
        self.vista.frames["ProductosFrame"] = ProductosFrame(master=self.vista.container, controlador=self)
        self.vista.frames["InventarioFrame"] = InventarioFrame(master=self.vista.container, controlador=self)

        # 3. Mostrar el frame de inicio
        # Esto usará la lógica de mostrar_frame para inicializar y mostrar el Login
        self.vista.mostrar_frame(LoginFrame, self)

    def iniciar(self):
        self.vista.iniciar_aplicacion()

    # ===============================================
    # 1. GESTIÓN DEL FLUJO DE VENTANAS
    # ===============================================

    def manejar_intento_login(self, usuario, contrasena):
        if self.modelo.validar_credenciales(usuario, contrasena):
            self.vista.mostrar_frame(MenuPrincipal, self)
        else:
            self.vista.vista_actual.mostrar_error("Usuario o contraseña incorrectos")

    def abrir_vista_productos(self):
        """Abre el formulario CRUD de productos."""
        # 🚀 IMPLEMENTACIÓN FINAL
        self.vista.mostrar_frame(ProductosFrame, self)

    def mostrar_menu_principal(self):
        """Método para regresar al Menú desde cualquier otra vista."""
        self.vista.mostrar_frame(MenuPrincipal, self)

    def abrir_vista_inventario(self):
        """Abre la vista de reportería de inventario."""
        self.vista.mostrar_frame("InventarioFrame", self)

    def cerrar_sesion(self):
        self.vista.mostrar_frame("LoginFrame", self)

    # ===============================================
    # 2. MÉTODOS DE GESTIÓN DE DATOS (CRUD)
    # ===============================================

    def registrar_producto(self, datos_producto: dict):
        """Llama al modelo para insertar datos."""
        exito = self.modelo.registrar_producto(
            datos_producto['codigo'],
            datos_producto['descripcion'],
            datos_producto['unidad_medida'],
            datos_producto['presentacion'],
            datos_producto['estado'],
            datos_producto['cantidad'],
            datos_producto['precio'],
            datos_producto['fecha_vencimiento']
        )
        if exito:
            messagebox.showinfo("Registro Exitoso", "El producto se ha registrado correctamente.")
            return True
        else:
            messagebox.showerror("Error de BD", "Hubo un problema al intentar registrar el producto.")
            return False

    def obtener_producto_por_id(self, producto_id):
        """
        Llama al modelo para obtener todos los detalles de un producto por su ID.
        """
        # Llama al método del Modelo
        return self.modelo.obtener_producto_por_id(producto_id)

    def mostrar_productos(self):
        """Pide los productos al Modelo."""
        return self.modelo.obtener_todos_productos()

    def buscar_productos(self, codigo=None, descripcion=None, fecha=None):
        """Llama al Modelo para buscar productos."""
        return self.modelo.buscar_producto(codigo, descripcion, fecha)

    def modificar_producto(self, id_producto, datos_producto: dict):
        """Recibe el ID y los datos del formulario, y llama al Modelo para UPDATE."""

        # El Modelo que me enviaste ya recibe los parámetros ordenados
        exito = self.modelo.modificar_producto(
            id_producto,
            datos_producto['codigo'],
            datos_producto['descripcion'],
            datos_producto['unidad_medida'],
            datos_producto['presentacion'],
            datos_producto['estado'],
            datos_producto['cantidad'],
            datos_producto['precio'],
            datos_producto['fecha_vencimiento']
        )
        if exito:
            messagebox.showinfo("Modificación Exitosa", "El producto se ha actualizado correctamente.")
            return True
        else:
            messagebox.showerror("Error de BD", "Hubo un problema al intentar modificar el producto.")
            return False

    def eliminar_producto(self, id_producto):
        """Recibe el ID del producto a eliminar y llama al Modelo para DELETE."""
        exito = self.modelo.eliminar_producto(id_producto)

        if exito:
            messagebox.showinfo("Eliminación Exitosa", "El producto se ha eliminado correctamente.")
            return True
        else:
            messagebox.showerror("Error de BD", "Hubo un problema al intentar eliminar el producto.")
            return False

    def obtener_datos_para_tabla(self):
        """
        Llama al Modelo para obtener la lista completa de productos.
        El Modelo retorna una lista de tuplas (incluyendo el ID_PRODUCTO primero).
        """
        # La función obtener_todos_productos ya fue añadida al Modelo
        return self.modelo.obtener_datos_para_tabla()