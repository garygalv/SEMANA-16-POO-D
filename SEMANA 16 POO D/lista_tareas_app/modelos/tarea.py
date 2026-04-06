class Tarea:
    """Clase que representa una tarea (Modelo)"""
    def __init__(self, id_tarea: int, descripcion: str, completada: bool = False):
        self.id = id_tarea
        self.descripcion = descripcion.strip()
        self.completada = completada

    def marcar_completada(self):
        self.completada = not self.completada  # Toggle

    def __str__(self):
        estado = "✓" if self.completada else "○"
        return f"{estado} {self.descripcion}"