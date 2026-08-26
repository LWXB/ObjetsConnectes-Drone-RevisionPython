
from drones.drone_lourd import DroneLourd
from drones.statut_drone import StatutDrone

if __name__ == "__main__":
    # from drones import ...
    drone_lourd = DroneLourd("Helvetica", 0, 0, 350)
    print(drone_lourd.identifiant)
    print(drone_lourd.batterie)
    drone_lourd.statut = StatutDrone.EN_LIVRAISON
    print(drone_lourd.statut)
    drone_lourd.PasserTick()
    print(drone_lourd.batterie)
