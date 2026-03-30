# ui/app_tkinter.py

import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Evento teclado ENTER
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Lista de tareas
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack()

        # Evento doble clic (extra)
        self.listbox.bind("<Double-1>", self.completar_tarea_evento)

        # Botones
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Añadir Tarea", command=self.agregar_tarea).grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Marcar Completada", command=self.completar_tarea).grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Eliminar", command=self.eliminar_tarea).grid(row=0, column=2, padx=5)

    # ---------------- EVENTOS ---------------- #

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def completar_tarea_evento(self, event):
        self.completar_tarea()

    # ---------------- FUNCIONES ---------------- #

    def agregar_tarea(self):
        descripcion = self.entry.get()

        if descripcion == "":
            messagebox.showwarning("Aviso", "Escribe una tarea")
            return

        self.servicio.agregar_tarea(descripcion)
        self.entry.delete(0, tk.END)
        self.actualizar_lista()

    def completar_tarea(self):
        seleccion = self.listbox.curselection()

        if not seleccion:
            return

        index = seleccion[0]
        tarea = self.servicio.obtener_tareas()[index]
        self.servicio.completar_tarea(tarea.id)
        self.actualizar_lista()

    def eliminar_tarea(self):
        seleccion = self.listbox.curselection()

        if not seleccion:
            return

        index = seleccion[0]
        tarea = self.servicio.obtener_tareas()[index]
        self.servicio.eliminar_tarea(tarea.id)
        self.actualizar_lista()

    def actualizar_lista(self):
        self.listbox.delete(0, tk.END)

        for tarea in self.servicio.obtener_tareas():
            texto = tarea.descripcion

            # Feedback visual
            if tarea.completada:
                texto = "[✔] " + texto

            self.listbox.insert(tk.END, texto)