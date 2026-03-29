# servicios/tarea_servicio.py

from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        # Lista donde se guardan las tareas
        self.tareas = []
        
        # Contador automático de ID
        self.contador_id = 1

    def agregar_tarea(self, descripcion):
        # Crear nueva tarea
        tarea = Tarea(self.contador_id, descripcion)
        
        # Guardar en la lista
        self.tareas.append(tarea)
        
        # Incrementar ID
        self.contador_id += 1
        
        return tarea

    def obtener_tareas(self):
        # Devuelve todas las tareas
        return self.tareas

    def completar_tarea(self, id):
        # Buscar tarea por ID y marcarla
        for tarea in self.tareas:
            if tarea.id == id:
                tarea.marcar_completada()

    def eliminar_tarea(self, id):
        # Elimina la tarea por ID
        self.tareas = [t for t in self.tareas if t.id != id]