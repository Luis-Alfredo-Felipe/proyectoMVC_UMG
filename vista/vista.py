import customtkinter as ctk

class VistaPrincipal(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.title("UMG - Sistema de Control - Tienda La Mejor")
        self.geometry("800x700")
        self.resizable(True, True)
        self.frames = {}

        self.container = ctk.CTkFrame(self)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.vista_actual = None

    def mostrar_frame(self, nombre_o_clase, controlador=None):
        frame = None

        if isinstance(nombre_o_clase, str):

            nombre = nombre_o_clase
            frame = self.frames.get(nombre)

            if frame is None:
                print(f"Error: El frame '{nombre}' no se encontró en 'self.frames'.")
                return
        else:
            FrameClase = nombre_o_clase
            nombre = FrameClase.__name__
            frame = self.frames.get(nombre)

            if frame is None:
                frame = FrameClase(master=self.container, controlador=controlador)
                self.frames[nombre] = frame

        if self.vista_actual:
            self.vista_actual.grid_forget()

        frame.grid(row=0, column=0, sticky="nsew")
        self.vista_actual = frame
        frame.tkraise()

    def iniciar_aplicacion(self):
        self.mainloop()