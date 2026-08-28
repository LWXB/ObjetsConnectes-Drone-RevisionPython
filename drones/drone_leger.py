from .drone import Drone


class DroneLeger(Drone):
    def __init__(self, identifiant, poids_maximal):
        super().__init__(identifiant, poids_maximal)

    def consommation_batterie(
        self,
    ):
        self.batterie -= 5
