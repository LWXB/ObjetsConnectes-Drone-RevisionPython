from drones.drone_lourd import DroneLourd
from drones.flotte import Flotte
from drones.livraison import Livraison

if __name__ == "__main__":
    # from drones import ...
    flotte: Flotte = Flotte(
        drones=[
            DroneLourd("Helvetica", 350),
            DroneLourd("ComicSans", 450),
            DroneLourd("Calibri", 300),
        ]
    )
    Livraison("Acier", 12.45, 102, 12)
    print("test")
    while True:
        flotte.PasserTick()
        flotte.AfficherDrones()
        entree: str = input("")
        if entree == "quit":
            break
