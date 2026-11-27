
class Cancion:

    def __init__(self, ruta):
        self.__ruta = ruta
        self.__nombre = ruta.replace("\\", "/").split("/")[-1]

    @property
    def ruta(self):
        return self.__ruta

    @property
    def nombre(self):
        return self.__nombre

    def __str__(self):
        return self.__nombre
