from .drone import Drone


class DroneLeger(Drone):
    def __init__(self, identifiant):
        super().__init__(identifiant, 50, 50)

    def __str__(self):
        return super().__str__()

    def consommation_batterie(
        self,
    ):
        self._batterie -= 5
