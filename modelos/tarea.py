# modelos/tarea.py

class Tarea:
    def __init__(self, id, descripcion):
        # Identificador único de la tarea
        self.id = id
        
        # Texto de la tarea
        self.descripcion = descripcion
        
        # Estado (False = pendiente, True = completada)
        self.completada = False

    def marcar_completada(self):
        # Cambia el estado a completada
        self.completada = True