
import pygame
from servicios.reproductor_base import ReproductorBase


class ReproductorPygame(ReproductorBase):

    def reproducir(self, ruta):
        pygame.mixer.music.load(ruta)
        pygame.mixer.music.play()

    def pausar(self):
        pygame.mixer.music.pause()

    def reanudar(self):
        pygame.mixer.music.unpause()

    def detener(self):
        pygame.mixer.music.stop()

    def cambiar_volumen(self, volumen):
        pygame.mixer.music.set_volume(volumen)
