# ABC : Abstract Base Classes
import math
import random
from abc import ABC, abstractmethod

from .livraison import Livraison
from .statut_drone import StatutDrone
from .statut_livraison import StatutLivraison


class Drone(ABC):
    """
    Classe de base pour tous les types de drônes
    """

    # Attributs de classe (directement dans le corps de la classe et pas dans le init)
    #   ==> Partagé par toutes les instances.
    _compteur_drones: int = 0

    def __init__(self, identifiant: str, poids_maximal: float) -> None:

        self.identifiant = identifiant + str(f"-{Drone._compteur_drones:0>2}")
        Drone._compteur_drones += 1

        self.latitude: float = 0
        self.longitude: float = 0

        self.poids_maximal: float = poids_maximal
        self.batterie: float = 100

        self.statut: StatutDrone = StatutDrone.AU_SOL
        self.livraison_actuelle: Livraison = None

        self.vitesse: float = 25.00
        self.pourcent_completion: float = 0

    def SeDeplacer(self, longitude: float, latitude: float):

        distance_longitude = self.longitude - longitude
        distance_latitude = self.latitude - latitude

        distance: float = math.hypot(abs(distance_longitude), abs(distance_latitude))
        if distance <= self.vitesse:
            self.latitude = latitude
            self.longitude = longitude
        else:
            angle = math.asin(distance_latitude / distance)
            self.latitude -= self.vitesse * math.sin(angle)

            if distance_longitude < 0:
                self.longitude += self.vitesse * math.cos(angle)
            else:
                self.longitude -= self.vitesse * math.cos(angle)

    def Livrer(self, livraison: Livraison):
        self.livraison_actuelle = livraison
        self.statut = StatutDrone.EN_LIVRAISON

    def PasserTick(self):
        match self.statut:
            case StatutDrone.EN_LIVRAISON:
                if self.livraison_actuelle != None:
                    self.consommation_batterie()
                    self.SeDeplacer(
                        self.livraison_actuelle.destination_longitude,
                        self.livraison_actuelle.destination_latitude,
                    )
                    if (
                        self.longitude == self.livraison_actuelle.destination_longitude
                        and self.latitude
                        == self.livraison_actuelle.destination_latitude
                    ):
                        self.livraison_actuelle.statut = StatutLivraison.LIVREE
                        self.statut = StatutDrone.EN_VOL
                        print(self.livraison_actuelle.nom + ": livrée")

            case StatutDrone.EN_VOL:
                self.consommation_batterie()
                self.SeDeplacer(0, 0)
                if self.longitude == 0 and self.latitude == 0:
                    self.statut = StatutDrone.AU_SOL

            case StatutDrone.EN_RECHARGE:
                self.batterie += 15
                self.batterie = min(self.batterie, 100)
            case StatutDrone.EN_PANNE:
                print(self.identifiant + ": B" + random.randrange(1, 50) * "E" + "P")
            case StatutDrone.AU_SOL:
                pass
        if self.batterie <= 0:
            self.statut = StatutDrone.EN_PANNE

    def CalculerPourcentLivraison(self):
        distance_totale_longitude = abs(
            0 - self.livraison_actuelle.destination_longitude
        )
        distance_totale_latitude = abs(0 - self.livraison_actuelle.destination_latitude)

        distance_totale: float = math.hypot(
            abs(distance_totale_longitude), abs(distance_totale_latitude)
        )

        distance_traversee_longitude = abs(
            self.longitude - self.livraison_actuelle.destination_longitude
        )
        distance_traversee_latitude = abs(
            self.latitude - self.livraison_actuelle.destination_latitude
        )

        distance_traversee: float = math.hypot(
            abs(distance_traversee_longitude), abs(distance_traversee_latitude)
        )

        return distance_traversee / distance_totale

    @abstractmethod
    def consommation_batterie(self):
        pass
