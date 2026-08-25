from enum import Enum


class StatutLivraison(Enum):
    EN_ATTENTE = "en attente"
    ASSIGNEE = "assignée"
    LIVREE = "livrée"
    ANNULEE = "annulée"
