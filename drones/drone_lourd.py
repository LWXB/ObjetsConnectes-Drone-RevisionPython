import math

from .drone import Drone


class DroneLourd(Drone):
    def __init__(self, identifiant, latitude, longitude, poids_maximal):
        super().__init__(identifiant, latitude, longitude, poids_maximal)

    def consommation_batterie(
        self,
    ):
        self.batterie -= (10) + 0.05
