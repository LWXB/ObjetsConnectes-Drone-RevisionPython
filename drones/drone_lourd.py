from .drone import Drone


class DroneLourd(Drone):
    def __init__(self, identifiant):
        super().__init__(identifiant, 500, 25)

    def __str__(self):
        return super().__str__()

    def consommation_batterie(
        self,
    ):
        if self.livraison_actuelle != None:
            self._batterie -= (
                5 * self.livraison_actuelle.poids_colis / self.poids_maximal + 5
            )
        else:
            self._batterie -= 5
