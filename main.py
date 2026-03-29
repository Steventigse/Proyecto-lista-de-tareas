# main.py

import tkinter as tk
from ui.app_tkinter import App

if __name__ == "__main__":
    # Crear ventana principal
    root = tk.Tk()
    
    # Cargar la aplicación
    app = App(root)
    
    # Ejecutar programa
    root.mainloop()