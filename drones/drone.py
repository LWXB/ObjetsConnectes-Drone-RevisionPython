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

    def __init__(self, identifiant: str, poids_maximal: float, vitesse: float) -> None:

        self.identifiant = identifiant + str(f"-{Drone._compteur_drones:0>2}")
        Drone._compteur_drones += 1

        self._latitude: float = 0
        self._longitude: float = 0

        self._poids_maximal: float = poids_maximal
        self._batterie: float = 100

        self._statut: StatutDrone = StatutDrone.AU_SOL
        self._livraison_actuelle: Livraison = None

        self._vitesse: float = vitesse

    @property
    def latitude(self):
        return self._latitude

    @property
    def longitude(self):
        return self._longitude

    @property
    def poids_maximal(self):
        return self._poids_maximal

    @property
    def batterie(self):
        return self._batterie

    @property
    def statut(self):
        return self._statut

    @property
    def livraison_actuelle(self):
        return self._livraison_actuelle

    def __str__(self):
        if len(self.identifiant) <= 25:
            return f"{self.identifiant.ljust(25, ' ')} [{f'{int(self._batterie / 10) * "|"}'.ljust(10, ' ')}]"
        else:
            return f"{self.identifiant.ljust(22, ' ')}... [{f'{int(self._batterie / 10) * "|"}'.ljust(10, ' ')}]"

    def SeDeplacer(self, longitude: float, latitude: float) -> None:

        distance_longitude = self._longitude - longitude
        distance_latitude = self._latitude - latitude

        distance: float = math.hypot(abs(distance_longitude), abs(distance_latitude))
        if distance <= self._vitesse:
            self._latitude = latitude
            self._longitude = longitude
        else:
            angle = math.asin(distance_latitude / distance)
            self._latitude -= self._vitesse * math.sin(angle)

            if distance_longitude < 0:
                self._longitude += self._vitesse * math.cos(angle)
            else:
                self._longitude -= self._vitesse * math.cos(angle)

    def Livrer(self, livraison: Livraison) -> None:
        self._livraison_actuelle = livraison
        self._statut = StatutDrone.EN_LIVRAISON

    def PasserTick(self) -> None:
        match self._statut:
            case StatutDrone.EN_LIVRAISON:
                if self._livraison_actuelle != None:
                    self.consommation_batterie()
                    self.SeDeplacer(
                        self._livraison_actuelle.destination_longitude,
                        self._livraison_actuelle.destination_latitude,
                    )
                    if (
                        self.longitude == self._livraison_actuelle.destination_longitude
                        and self.latitude
                        == self._livraison_actuelle.destination_latitude
                    ):
                        self._livraison_actuelle.statut = StatutLivraison.LIVREE
                        self._statut = StatutDrone.EN_VOL
                        print(self._livraison_actuelle.nom + ": livrée")

            case StatutDrone.EN_VOL:
                self.consommation_batterie()
                self.SeDeplacer(0, 0)
                if self.longitude == 0 and self.latitude == 0:
                    self._statut = StatutDrone.EN_RECHARGE

            case StatutDrone.EN_RECHARGE:
                self._batterie += 10
                self._batterie = min(self.batterie, 100)
                if self._batterie >= 100:
                    self._batterie = 100
                    self._statut = StatutDrone.AU_SOL
            case StatutDrone.EN_PANNE:
                print(self.identifiant + ": B" + random.randrange(1, 50) * "E" + "P")
            case StatutDrone.AU_SOL:
                pass
        if self._batterie <= 0:
            self._batterie = 0
            self._statut = StatutDrone.EN_PANNE

    def CalculerPourcentLivraison(self) -> float:
        if self._livraison_actuelle != None:
            distance_totale_longitude = abs(
                0 - self._livraison_actuelle.destination_longitude
            )
            distance_totale_latitude = abs(
                0 - self._livraison_actuelle.destination_latitude
            )

            distance_totale: float = math.hypot(
                abs(distance_totale_longitude), abs(distance_totale_latitude)
            )

            distance_traversee: float = math.hypot(
                abs(self.longitude), abs(self.latitude)
            )

            return 100 * distance_traversee / distance_totale
        else:
            return 100

    @abstractmethod
    def consommation_batterie(self):
        pass
