from drones.drone_leger import DroneLeger
from drones.drone_lourd import DroneLourd
from drones.flotte import Flotte
from drones.livraison import Livraison

if __name__ == "__main__":
    # from drones import ...
    flotte: Flotte = Flotte(
        drones=[
            DroneLourd("Helvetica", 350),
            DroneLourd("Comic-Sans", 450),
            DroneLourd("Roboto", 300),
            DroneLeger("Calibri", 50),
            DroneLeger("Times-New-Roman", 50),
            DroneLeger("Arial", 50),
        ]
    )
    livraison1 = Livraison("Acier", 12.45, 102, 12)
    livraison2 = Livraison("Acier", 200, 120, 300)

    flotte._drones[1].Livrer(livraison1)
    flotte._drones[0].Livrer(livraison2)

    while True:
        flotte.PasserTick()
        flotte.AfficherDrones()
        entree: str = input("")
        if entree == "quit":
            break
