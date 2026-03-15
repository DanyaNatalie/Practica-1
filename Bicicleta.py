#importar
from .Vehiculo import Vehiculo

class Bicicleta(Vehiculo):
    def __init__(self, marca: str, modelo: str, año: int, 
                 tipo: str, numero_velocidades: int):
        # Le pasamos a Vehiculo solo los 3 datos que conoce
        super().__init__(marca, modelo, año)
        
        # Guardamos el dato extra que es solo de la bicicleta
        self.tipo = tipo 
        self._numero_velocidades = numero_velocidades
        self.cambio_actual = 1

    def cambio_velocidad(self) -> None:
         print(f"cambiando de velocidad... velocidad actual: {self.cambio_actual}")

    def sonar_campana(self) -> None:
         print("TIN TIN")


    def obtener_informacion(self) -> str:
        return f"Bicicleta: {self._marca} {self._modelo} ({self._año}) - Tipo: {self.tipo} - Velocidades: {self._numero_velocidades}"