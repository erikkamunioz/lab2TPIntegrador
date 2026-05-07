from vehiculo import Vehiculo

class Auto(Vehiculo):
    def calcular_costo(self):
        return self._precio_base + 500  # Impuesto fijo para autos

class Moto(Vehiculo):
    def calcular_costo(self):
        return self._precio_base + 200  # Impuesto menor para motos