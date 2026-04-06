# servicios/tarea_servicio.py
from modelos.tarea import Tarea
import json
import os

class TareaServicio:
    def __init__(self, archivo="tareas.json"):
        self.archivo = archivo
        self.tareas: list[Tarea] = []
        self.cargar_tareas()

    def agregar_tarea(self, descripcion: str) -> bool:
        if not descripcion or not descripcion.strip():
            return False
        nueva_tarea = Tarea(descripcion.strip())
        self.tareas.append(nueva_tarea)
        self.guardar_tareas()
        return True

    def marcar_completada(self, indice: int) -> bool:
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].marcar_como_completada()
            self.guardar_tareas()
            return True
        return False

    def eliminar_tarea(self, indice: int) -> bool:
        if 0 <= indice < len(self.tareas):
            self.tareas.pop(indice)
            self.guardar_tareas()
            return True
        return False

    def obtener_tareas(self) -> list[Tarea]:
        return self.tareas.copy()

    def guardar_tareas(self):
        """Guarda las tareas en un archivo JSON"""
        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                json.dump([{
                    "descripcion": t.descripcion,
                    "completada": t.completada
                } for t in self.tareas], f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Error al guardar tareas: {e}")

    def cargar_tareas(self):
        """Carga las tareas desde el archivo JSON"""
        if not os.path.exists(self.archivo):
            return
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
                self.tareas = []
                for item in datos:
                    tarea = Tarea(item["descripcion"])
                    tarea.completada = item.get("completada", False)
                    self.tareas.append(tarea)
        except Exception as e:
            print(f"Error al cargar tareas: {e}")