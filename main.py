from controlador.controlador import AplicacionControlador
from modelo.modelo import Modelo
import customtkinter as ctk

if __name__ == "__main__":  # Configuración global de CustomTkinter
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    modelo = Modelo()  # Inicializar el Modelo (Datos y DB)

    controlador = AplicacionControlador(modelo)
    controlador.iniciar()  # Arrancar la aplicación (inicia el mainloop)
