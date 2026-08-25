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
        self.nom: str = nom
        self.statut: StatutLivraison = StatutLivraison.EN_ATTENTE
        self.poids_colis: float = poids_colis
        self.destination_latitude: float = destination_latitude
        self.destination_longitude: float = destination_longitude
