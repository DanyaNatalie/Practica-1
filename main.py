from Modelos.Automovil   import Automovil
from Modelos.Motocicleta import Motocicleta
from Modelos.Camion      import Camion
from Modelos.Bicicleta   import Bicicleta

def acelerar_todos(vehiculos: list, veces: int = 3) -> None:
    """Acelera todos los vehículos de la lista 'veces' veces"""
    for v in vehiculos:
        for _ in range(veces):
            v.acelerar()

def frenar_todos(vehiculos: list) -> None:
    """Frena todos los vehículos hasta detenerlos"""
    for v in vehiculos:
        while v._velocidad_actual > 0:
            v.frenar()

def reporte_flota(vehiculos: list) -> None:
    """Procesa y muestra el estado de una lista de vehículos."""
    print("\n" + "*" * 55)
    print("           REPORTE DE LA FLOTA") 
    print("*" * 55)
    
    for i, v in enumerate(vehiculos, 1):
        # Aceleramos cada uno (Polimorfismo en acción) 
        v.acelerar() 
        # Mostramos su info específica
        print(f"{i}. {v.obtener_informacion()}")
    
    print(f"\nVehiculos en la flota: {len(vehiculos)}")
    print("*" * 55)


def main():


    print("=" * 55)
    print("     SISTEMA DE GESTIÓN DE VEHÍCULOS")
    print("=" * 55)

    # ── Automóvil ──────────────────────────────────────
    print("\n--- AUTOMÓVIL ---")
    auto = Automovil("Toyota", "Corolla", 2023, 4, "Automática")
    print(auto.obtener_informacion())
    auto.acelerar()
    auto.activar_aire_acondicionado()
    auto.usar_limpiaparabrisas("media")
    auto.frenar()


    # ── Motocicleta ────────────────────────────────────
    print("\n--- MOTOCICLETA ---")
    moto = Motocicleta("Yamaha", "YZF-R6", 2022, 600)
    moto.levantar_caballete()
    moto.ponerse_casco()
    moto.acelerar()
    moto.hacer_caballito()  

    # ── Camión ─────────────────────────────────────────
    print("\n--- CAMIÓN ---")
    camion = Camion("Volvo", "FH16", 2021, 25.0, 3)
    camion.cargar(10.5)
    camion.cargar(30.0) # Este fallará por exceder capacidad
    camion.cargar(10)
    print(f"Carga actual del camión: {camion.porcentaje_carga()}%")

    # ── Bicicleta  ──────────────────────────
    print("\n--- BICICLETA ---") 
    bicicleta = Bicicleta("LOKO", "Modls", 2020, "Montaña", 6) 
    print(bicicleta.obtener_informacion())
    bicicleta.sonar_campana()
    bicicleta.cambio_velocidad()
    print(bicicleta.obtener_informacion()) 

    # ── Polimorfismo ───────────────────────────────────
    print("\n--- POLIMORFISMO ---")
    flota = [auto, moto, camion, bicicleta]
    reporte_flota(flota)

    acelerar_todos(flota, veces=2) 

    print("\nInformación actualizada de la flota:")
    for i, v in enumerate(flota, 1):
        print(f"  {i}. {v.obtener_informacion()}")

    frenar_todos(flota)

if __name__ == "__main__":
    main()