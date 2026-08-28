from drones.drone_leger import DroneLeger
from drones.drone_lourd import DroneLourd
from drones.flotte import Flotte
from drones.livraison import Livraison

if __name__ == "__main__":
    # from drones import ...
    flotte: Flotte = Flotte(
        drones=[
            DroneLourd("Helvetica"),
            DroneLourd("Comic-Sans"),
            DroneLourd("Roboto"),
            DroneLeger("Calibri"),
            DroneLeger("Times-New-Roman"),
            DroneLeger("Arial"),
        ]
    )
    livraison1 = Livraison("Pantoufles", 12.45, 102, 12)
    livraison2 = Livraison("Acier", 200, 120, 300)
    livraison3 = Livraison("Chaussettes et Sandales", 5, 250, 50)
    livraison4 = Livraison("Figurine Johnny (Guilty Gear)", 10, -150, 25)

    flotte._drones[0].Livrer(livraison1)
    flotte._drones[1].Livrer(livraison2)
    flotte._drones[2].Livrer(livraison3)
    flotte._drones[3].Livrer(livraison4)

    while True:
        print("-" * 50)
        print("Notifications:")
        flotte.PasserTick()
        print("-" * 50)
        print("Statut des drones:")
        flotte.AfficherDrones()
        entree: str = input("")
        if entree == "quit":
            break
