# ui/app_tkinter.py
import tkinter as tk
from tkinter import messagebox, ttk
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Lista de Tareas - Semana 16")
        self.root.geometry("700x620")
        self.root.configure(bg="#f0f2f5")

        self.servicio = TareaServicio()  # Con persistencia JSON

        self._crear_widgets()
        self._configurar_atajos_teclado()
        self.actualizar_lista()

    def _crear_widgets(self):
        # Título
        ttk.Label(self.root, text="📋 Mi Lista de Tareas", 
                 font=("Helvetica", 16, "bold")).pack(pady=15)

        # Frame de entrada
        frame_entrada = ttk.Frame(self.root)
        frame_entrada.pack(pady=10, padx=40, fill="x")

        self.entrada = ttk.Entry(frame_entrada, font=("Arial", 12), width=60)
        self.entrada.pack(side="left", expand=True, fill="x", padx=(0, 10))
        self.entrada.focus()

        ttk.Button(frame_entrada, text="Añadir", command=self.agregar_tarea).pack(side="right")

        # Frame de la lista
        frame_lista = ttk.Frame(self.root)
        frame_lista.pack(pady=15, padx=40, fill="both", expand=True)

        self.listbox = tk.Listbox(
            frame_lista,
            font=("Arial", 11),
            selectmode=tk.SINGLE,
            bg="white",
            fg="#333333",                    # color normal
            height=18,
            selectbackground="#4a90e2",
            selectforeground="white"
        )
        scrollbar = ttk.Scrollbar(frame_lista, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scrollbar.set)

        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Botones (como aparecen en tu imagen)
        frame_botones = ttk.Frame(self.root)
        frame_botones.pack(pady=15)

        ttk.Button(frame_botones, text="✅ Marcar Completada (C)", 
                  command=self.marcar_completada).pack(side="left", padx=8)
        
        ttk.Button(frame_botones, text="🗑 Eliminar (Supr / D)", 
                  command=self.eliminar_tarea).pack(side="left", padx=8)
        
        ttk.Button(frame_botones, text="Salir (Esc)", 
                  command=self.root.quit).pack(side="left", padx=8)

        # Instrucciones de atajos
        ttk.Label(self.root, 
                 text="Atajos: Enter = Añadir | C = Completar | Supr o D = Eliminar | Esc = Cerrar",
                 font=("Arial", 9), foreground="#555555").pack(pady=10)

    def _configurar_atajos_teclado(self):
        # Atajos solicitados en la tarea
        self.root.bind("<Return>", lambda e: self.agregar_tarea())
        self.root.bind("<Escape>", lambda e: self.root.quit())

        self.root.bind("<KeyPress-c>", lambda e: self.marcar_completada())
        self.root.bind("<KeyPress-C>", lambda e: self.marcar_completada())

        self.root.bind("<Delete>", lambda e: self.eliminar_tarea())
        self.root.bind("<KeyPress-d>", lambda e: self.eliminar_tarea())
        self.root.bind("<KeyPress-D>", lambda e: self.eliminar_tarea())

        # Doble clic también marca como completada
        self.listbox.bind("<Double-Button-1>", lambda e: self.marcar_completada())

    def agregar_tarea(self):
        texto = self.entrada.get().strip()
        if texto:
            self.servicio.agregar_tarea(texto)
            self.entrada.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Advertencia", "La tarea no puede estar vacía.")

    def marcar_completada(self):
        seleccion = self.listbox.curselection()
        if seleccion:
            if self.servicio.marcar_completada(seleccion[0]):
                self.actualizar_lista()
        else:
            messagebox.showinfo("Info", "Selecciona una tarea para marcarla como completada.")

    def eliminar_tarea(self):
        seleccion = self.listbox.curselection()
        if seleccion:
            if self.servicio.eliminar_tarea(seleccion[0]):
                self.actualizar_lista()
        else:
            messagebox.showinfo("Info", "Selecciona una tarea para eliminar.")

    def actualizar_lista(self):
        self.listbox.delete(0, tk.END)
        
        for i, tarea in enumerate(self.servicio.obtener_tareas()):
            estado = "✅" if tarea.completada else "⭕"
            texto = f"{estado} {tarea.descripcion}"
            self.listbox.insert(tk.END, texto)
            
            # Corrección del error: usar "foreground" en vez de "fg"
            if tarea.completada:
                self.listbox.itemconfig(i, foreground="gray")