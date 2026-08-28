from .statut_livraison import StatutLivraison


class Livraison:
    """
    Classe des livraisons effectuées par les drones
    """

    def __init__(
        self,
        nom: str,
        poids_colis: float,
        destination_longitude: float,
        destination_latitude: float,
    ):
        self._nom: str = nom
        self._statut: StatutLivraison = StatutLivraison.EN_ATTENTE
        self._poids_colis: float = poids_colis
        self._destination_latitude: float = destination_latitude
        self._destination_longitude: float = destination_longitude

    @property
    def nom(self):
        return self._nom

    @property
    def statut(self):
        return self._statut

    @statut.setter
    def statut(self, statut: StatutLivraison):
        self._statut = statut

    @property
    def poids_colis(self):
        return self._poids_colis

    @property
    def destination_latitude(self):
        return self._destination_latitude

    @property
    def destination_longitude(self):
        return self._destination_longitude
