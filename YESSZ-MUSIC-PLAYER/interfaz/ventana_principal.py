
import tkinter as tk
from tkinter import filedialog, messagebox
import pygame
import os

from modelos.cancion import Cancion
from modelos.lista_reproduccion import ListaReproduccion
from servicios.reproductor_pygame import ReproductorPygame


class VentanaPrincipal:

    def __init__(self):
        pygame.mixer.init()

        self.ventana = tk.Tk()
        self.ventana.title("YESSZ MUSIC PLAYER")
        self.ventana.geometry("700x550")
        self.ventana.configure(bg="#101020")

        self.lista_reproduccion = ListaReproduccion()
        self.reproductor = ReproductorPygame()

        titulo = tk.Label(
            self.ventana,
            text="YESSZ MUSIC PLAYER",
            font=("Arial", 25, "bold"),
            fg="#00D9FF",
            bg="#101020"
        )
        titulo.pack(pady=20)

        self.lista = tk.Listbox(
            self.ventana,
            width=65,
            height=14,
            bg="#202038",
            fg="white",
            font=("Arial", 11),
            selectbackground="#00AACC"
        )
        self.lista.pack(pady=15)

        tk.Button(
            self.ventana,
            text="AGREGAR CANCIONES",
            command=self.agregar_canciones,
            bg="#00AACC",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(pady=10)

        controles = tk.Frame(
            self.ventana,
            bg="#101020"
        )
        controles.pack(pady=15)

        botones = [
            ("⏮ ANTERIOR", self.anterior),
            ("▶ REPRODUCIR", self.reproducir),
            ("⏸ PAUSAR", self.pausar),
            ("▶ REANUDAR", self.reanudar),
            ("⏹ DETENER", self.detener),
            ("⏭ SIGUIENTE", self.siguiente)
        ]

        for texto, comando in botones:
            tk.Button(
                controles,
                text=texto,
                command=comando,
                font=("Arial", 9, "bold")
            ).pack(side="left", padx=3)

        tk.Label(
            self.ventana,
            text="VOLUMEN",
            fg="white",
            bg="#101020"
        ).pack()

        self.volumen = tk.Scale(
            self.ventana,
            from_=0,
            to=100,
            orient="horizontal",
            command=self.cambiar_volumen,
            bg="#101020",
            fg="white",
            highlightthickness=0
        )
        self.volumen.set(70)
        self.volumen.pack()

        self.cambiar_volumen(70)

    def agregar_canciones(self):
        archivos = filedialog.askopenfilenames(
            filetypes=[
                ("Archivos de audio", "*.mp3 *.wav *.ogg")
            ]
        )

        for archivo in archivos:
            cancion = Cancion(archivo)
            self.lista_reproduccion.agregar(cancion)
            self.lista.insert("end", cancion.nombre)

    def reproducir(self):
        seleccion = self.lista.curselection()

        if not seleccion:
            messagebox.showwarning(
                "Aviso",
                "Selecciona una canción primero"
            )
            return

        cancion = self.lista_reproduccion.seleccionar(
            seleccion[0]
        )

        try:
            self.reproductor.reproducir(cancion.ruta)
        except (pygame.error, OSError) as error:
            messagebox.showerror("Error", str(error))

    def pausar(self):
        self.reproductor.pausar()

    def reanudar(self):
        self.reproductor.reanudar()

    def detener(self):
        self.reproductor.detener()

    def cambiar_volumen(self, valor):
        self.reproductor.cambiar_volumen(
            float(valor) / 100
        )

    def siguiente(self):
        cancion = self.lista_reproduccion.siguiente()

        if cancion:
            indice = self.lista.curselection()
            self.lista.selection_clear(0, "end")

            indice_actual = self.lista_reproduccion.seleccionar(
                self.lista_reproduccion.obtener_canciones().index(cancion)
            )

            posicion = self.lista_reproduccion.obtener_canciones().index(cancion)
            self.lista.selection_set(posicion)
            self.lista.activate(posicion)

            self.reproductor.reproducir(cancion.ruta)

    def anterior(self):
        cancion = self.lista_reproduccion.anterior()

        if cancion:
            posicion = self.lista_reproduccion.obtener_canciones().index(cancion)
            self.lista.selection_clear(0, "end")
            self.lista.selection_set(posicion)
            self.lista.activate(posicion)
            self.reproductor.reproducir(cancion.ruta)

    def iniciar(self):
        self.ventana.mainloop()
