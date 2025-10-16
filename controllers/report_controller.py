# controllers/report_controller.py

from models.player import Player
from models.tournament import Tournament


class ReportController:
    """Contrôleur pour générer des rapports sur les joueurs et tournois."""

    def __init__(self, persistence_controller):
        self.db = persistence_controller.db
        self.table_tournois = self.db.table("tournois")
        self.table_joueurs = self.db.table("joueurs")

    def lister_joueurs(self, ordre="alpha"):
        """
        Retourne la liste de tous les joueurs.

        Args:
            ordre (str): 'alpha' pour ordre alphabétique, 'classement' pour ordre par classement.

        Returns:
            list[Player]: Liste des objets Player triés.
        """
        joueurs = [Player.deserialize(j) for j in self.table_joueurs.all()]

        if ordre == "alpha":
            return sorted(joueurs, key=lambda x: (x.nom_de_famille, x.prenom))
        if ordre == "classement":
            return sorted(joueurs, key=lambda x: x.classement, reverse=True)

        return joueurs

    def lister_joueurs_tournoi(self, id_tournoi, ordre="alpha"):
        """
        Retourne la liste des joueurs d'un tournoi spécifique.

        Args:
            id_tournoi (int): ID du tournoi.
            ordre (str): 'alpha' ou 'classement' pour le tri.

        Returns:
            list[Player]: Liste des objets Player participants au tournoi.
        """
        tournoi_data = self.table_tournois.get(doc_id=int(id_tournoi))
        if not tournoi_data:
            return []

        tournoi = Tournament.deserialize(tournoi_data)

        joueurs = [
            self.table_joueurs.get(doc_id=int(j_id))
            for j_id in tournoi.liste_des_joueurs
        ]
        joueurs = [Player.deserialize(j) for j in joueurs if j]

        if ordre == "alpha":
            return sorted(joueurs, key=lambda x: (x.nom_de_famille, x.prenom))
        if ordre == "classement":
            return sorted(joueurs, key=lambda x: x.classement, reverse=True)

        return joueurs
