import customtkinter as ctk
from tkinter import messagebox


class LoginFrame(ctk.CTkFrame):
    def __init__(self, master, controlador):
        # El master es la Ventana Raíz (VistaPrincipal)
        super().__init__(master, corner_radius=20, fg_color="#9ef0fd")  # Color principal del diseño
        self.controlador = controlador

        # Configuración para centrar el contenido
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Frame interno para contener los widgets y aplicar un margen (simulando tu diseño)
        inner_frame = ctk.CTkFrame(self, fg_color="#9ef0fd")
        inner_frame.grid(row=0, column=0, padx=50, pady=50)

        # Título
        titulo = ctk.CTkLabel(inner_frame, text="TIENDA LA MEJOR", font=("Arial Black", 22), text_color="#070261")
        titulo.grid(row=0, column=0, columnspan=2, pady=(10, 20))

        # Icono de Engranaje (solo para referencia visual, ctk no maneja imágenes fácilmente sin importarlas)
        # Puedes añadir un icono de ctkFont aquí:
        icon = ctk.CTkLabel(inner_frame, text="⚙️", font=("Arial", 35), text_color="#070261")
        icon.grid(row=0, column=2, padx=(5, 0), pady=(10, 20), sticky="e")

        # Campos de entrada

        ctk.CTkLabel(inner_frame, text="USUARIO", text_color="#070261").grid(row=1, column=0, padx=10, pady=(10, 0),
                                                                             sticky="w")
        self.entrada_usuario = ctk.CTkEntry(inner_frame, placeholder_text="", corner_radius=10, width=200)
        self.entrada_usuario.grid(row=1, column=1, columnspan=2, padx=10, pady=(10, 0), sticky="ew")

        ctk.CTkLabel(inner_frame, text="CONTRASEÑA", text_color="#070261").grid(row=2, column=0, padx=10, pady=(10, 0),
                                                                                sticky="w")
        self.entrada_contra = ctk.CTkEntry(inner_frame, placeholder_text="", show="•", corner_radius=10, width=200)
        self.entrada_contra.grid(row=2, column=1, columnspan=2, padx=10, pady=(10, 0), sticky="ew")

        # Botones
        boton_login = ctk.CTkButton(inner_frame, text="ACEPTAR", corner_radius=10, fg_color="green", hover_color="#27AE60",
                                    command=self._enviar_login)
        boton_login.grid(row=3, column=1, padx=5, pady=30, sticky="ew")

        boton_cancelar = ctk.CTkButton(inner_frame, text="SALIR", corner_radius=10, fg_color="orange", hover_color="#D35400",
                                       command=master.quit)
        boton_cancelar.grid(row=3, column=2, padx=5, pady=30, sticky="ew")

        # Footer
        footer_line = ctk.CTkFrame(self, height=5, fg_color="#F47C26")  # Línea naranja
        footer_line.grid(row=1, column=0, sticky="ew")

        footer = ctk.CTkLabel(self, text="SISTEMA DE CONTROL", text_color="#F47C26", font=("Arial", 25, "bold"))
        footer.grid(row=2, column=0, pady=(0, 20))

    def _enviar_login(self):
        """Extrae los datos y Llama al Controlador."""
        usuario = self.entrada_usuario.get()
        contrasena = self.entrada_contra.get()

        # 🚀 Llama al Controlador para validar y gestionar la transición
        self.controlador.manejar_intento_login(usuario, contrasena)

    def mostrar_error(self, mensaje):
        """Método llamado por el Controlador si falla la validación."""
        messagebox.showerror("Error de Acceso", mensaje)

    def limpiar_campos(self):
        self.entrada_usuario.delete(0, 'end')
        self.entrada_contra.delete(0, 'end')
