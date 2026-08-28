from .drone import Drone


class DroneLourd(Drone):
    def __init__(self, identifiant, poids_maximal):
        super().__init__(identifiant, poids_maximal)

    def consommation_batterie(
        self,
    ):
        if self.livraison_actuelle != None:
            self.batterie -= 0.05 * self.livraison_actuelle.poids_colis + 5
        else:
            self.batterie -= 5
