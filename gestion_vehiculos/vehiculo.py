class Vehiculo:
    def __init__(self, modelo, precio_base):
        self.modelo = modelo
        self._precio_base = precio_base  # Encapsulamiento[cite: 4]

    def calcular_costo(self):
        # Método a ser sobrescrito (Polimorfismo)
        pass