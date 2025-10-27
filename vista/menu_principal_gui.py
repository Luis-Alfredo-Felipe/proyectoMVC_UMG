import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk


class MenuPrincipal(ctk.CTkFrame):  #

    def __init__(self, master, controlador):
        super().__init__(master, corner_radius=20, fg_color="#9ef0fd")
        self.controlador = controlador
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.producto_id = None
        self.menu_container = ctk.CTkFrame(self, fg_color="transparent")
        self.menu_container.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")

        self._configurar_widgets()

    def _configurar_widgets(self):
        # --- Cargar Imagen ---
        try:
            # ⚠️ AJUSTA ESTA RUTA: Reemplaza 'ruta/a/tu/imagen.png' con la ubicación real
            imagen_path = "vista/logo.png"

            # Cargar la imagen y redimensionarla (ej. 100x100 píxeles)
            imagen_logo = Image.open(imagen_path).resize((150, 150))

            # Convertir a formato CTk compatible
            self.logo_ctk = ctk.CTkImage(light_image=imagen_logo, size=(100, 100))

        except FileNotFoundError:
            # Esto te ayudará a saber si la ruta está mal
            print(f"Error: No se encontró la imagen en {imagen_path}")
            self.logo_ctk = None  # Opcional: usar un None si falla

        # El contenedor es self.menu_container (que creaste en __init__)
        contenedor = self.menu_container

        if self.logo_ctk:  # Solo si la imagen se cargó correctamente
            label_logo = ctk.CTkLabel(
                contenedor,
                text="",  # Importante: Dejar el texto vacío
                image=self.logo_ctk,  # 👈 Usar la imagen cargada
                compound="top"  # Coloca la imagen en el centro del label (por defecto)
            )
            label_logo.pack(pady=(0, 10))  # Espacio debajo del logo

        label_titulo = ctk.CTkLabel(
            contenedor,  # 👈 CAMBIO: Usar 'contenedor' (self.menu_container)
            text="***** TIENDA LA MEJOR *****",
            font=("Arial", 25, "bold"),
            text_color="#070261"
        )
        label_titulo.pack(pady=(30, 40))

        btn_productos = ctk.CTkButton(
            contenedor,  # 👈 CAMBIO
            text="PRODUCTOS",
            fg_color="#F47C26",
            # ... (resto de los argumentos) ...
            command=self.controlador.abrir_vista_productos
        )
        btn_productos.pack(pady=10)

        btn_inventario = ctk.CTkButton(
            contenedor,  # 👈 CAMBIO
            text="INVENTARIO DE PRODUCTOS",
            # ... (resto de los argumentos) ...
            command=lambda: self.controlador.abrir_vista_inventario()
        )
        btn_inventario.pack(pady=10)

        btn_salir = ctk.CTkButton(
            contenedor,  # 👈 CAMBIO
            text="SALIR",
            # ... (resto de los argumentos) ...
            command=self.controlador.cerrar_sesion
        )
        btn_salir.pack(pady=(40, 10))
