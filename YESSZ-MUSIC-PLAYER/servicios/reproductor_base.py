
from abc import ABC, abstractmethod


class ReproductorBase(ABC):

    @abstractmethod
    def reproducir(self, ruta):
        pass

    @abstractmethod
    def pausar(self):
        pass

    @abstractmethod
    def detener(self):
        pass

    @abstractmethod
    def cambiar_volumen(self, volumen):
        pass
