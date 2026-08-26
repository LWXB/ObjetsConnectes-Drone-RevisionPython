# ABC : Abstract Base Classes
from abc import ABC, abstractmethod
from datetime import datetime
from random import uniform
from re import match

from .livraison import Livraison
from .statut_drone import StatutDrone


class Drone(ABC):
    """
    Classe de base pour tous les types de drônes
    """

    # Attributs de classe (directement dans le corps de la classe et pas dans le init)
    #   ==> Partagé par toutes les instances.
    _compteur_drones: int = 0

    def __init__(
        self, identifiant: str, latitude: float, longitude: float, poids_maximal: float
    ) -> None:

        self.identifiant = identifiant + "_A" + str(Drone._compteur_drones) 
        Drone._compteur_drones += 1

        self.latitude: float = latitude
        self.longitude: float = longitude

        self.poids_maximal: float = poids_maximal
        self.batterie: float = 100

        self.statut: StatutDrone = StatutDrone.AU_SOL
        self.livraison_actuelle: Livraison

    def SeDeplacer(self, longitude: float, latitude: float):
        return


    def PasserTick(self):
        match self.statut:
            case StatutDrone.EN_LIVRAISON:
                self.consommation_batterie()
                if self.batterie <= 0:
                    self.statut = StatutDrone.EN_PANNE
            case StatutDrone.EN_VOL:
                self.consommation_batterie()
                if self.batterie <= 0:
                    self.statut = StatutDrone.EN_PANNE
            case StatutDrone.EN_RECHARGE:
                self.batterie += 15
                self.batterie = min(self.batterie, 100)
            case StatutDrone.EN_PANNE:
                pass
            case StatutDrone.AU_SOL:
                pass

    @abstractmethod
    def consommation_batterie(self):
        pass
