from .drone import Drone


class Flotte:
    """
    Classe des flottes de drones
    """

    def __init__(self):
        self._drones: list
        self._livraisons_en_attente: list
