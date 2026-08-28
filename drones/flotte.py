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
                        f"{drone.identifiant} [{f'{drone.batterie:.0f}'}%]: Livraison en cours... ({f'{drone.CalculerPourcentLivraison():.0f}'}% du trajet)"
                    )
                case StatutDrone.EN_VOL:
                    print(
                        f"{drone.identifiant} [{f'{drone.batterie:.0f}'}%]: Livraison terminée, retour au bercail. (à {f'{drone.longitude:.0f}'}:{f'{drone.latitude:.0f}'})"
                    )
                case StatutDrone.EN_PANNE:
                    print(
                        f"{drone.identifiant} [{f'{drone.batterie:.0f}'}%]: À cours de batterie, a besoin d'aide. (à {f'{drone.longitude:.0f}'}:{f'{drone.latitude:.0f}'})"
                    )
                case StatutDrone.EN_RECHARGE:
                    print(
                        f"{drone.identifiant} [{f'{drone.batterie:.0f}'}%]: Recharge en cours."
                    )
                case StatutDrone.AU_SOL:
                    print(
                        f"{drone.identifiant} [{f'{drone.batterie:.0f}'}%]: En attente de livraison."
                    )

    def PasserTick(self):
        for drone in self._drones:
            drone.PasserTick()
