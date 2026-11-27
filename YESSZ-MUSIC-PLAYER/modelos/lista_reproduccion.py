
class ListaReproduccion:

    def __init__(self):
        self.__canciones = []
        self.__indice_actual = 0

    def agregar(self, cancion):
        self.__canciones.append(cancion)

    def obtener_canciones(self):
        return self.__canciones.copy()

    def seleccionar(self, indice):
        if 0 <= indice < len(self.__canciones):
            self.__indice_actual = indice
            return self.__canciones[indice]
        return None

    def siguiente(self):
        if self.__canciones:
            self.__indice_actual = (
                self.__indice_actual + 1
            ) % len(self.__canciones)
            return self.__canciones[self.__indice_actual]
        return None

    def anterior(self):
        if self.__canciones:
            self.__indice_actual = (
                self.__indice_actual - 1
            ) % len(self.__canciones)
            return self.__canciones[self.__indice_actual]
        return None
