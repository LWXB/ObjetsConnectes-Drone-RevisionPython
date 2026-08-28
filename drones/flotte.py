from .drone import Drone
from .statut_drone import StatutDrone


class Flotte:
    """
    Classe des flottes de drones
    """

    def __init__(self, drones: list):
        self._drones: list = drones
        self._livraisons_en_attente: list = []

    def AfficherDrones(self):
        for drone in self._drones:
            match drone.statut:
                case StatutDrone.EN_LIVRAISON:
                    print(
                        f"{drone.identifiant} [{drone.batterie}]: Livraison en cours... ({drone.CalculerPourcentLivraison()} complété)"
                    )
                case StatutDrone.EN_VOL:
                    print(
                        f"{drone.identifiant} [{drone.batterie}]: Livraison terminée, retour au bercail."
                    )
                case StatutDrone.EN_PANNE:
                    print(
                        f"{drone.identifiant} [{drone.batterie}]: À cours de batterie, a besoin d'aide."
                    )
                case StatutDrone.EN_RECHARGE:
                    print(f"{drone.identifiant} [{drone.batterie}]: Recharge en cours.")
                case StatutDrone.AU_SOL:
                    print(
                        f"{drone.identifiant} [{drone.batterie}]: En attente de livraison."
                    )

    def PasserTick(self):
        for drone in self._drones:
            drone.PasserTick()
