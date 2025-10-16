# controllers/player_controller.py
from tinydb import Query
from models.player import Player


class PlayerController:
    """Contrôleur pour gérer les joueurs."""

    def __init__(self, persistence: object):
        self.db = persistence.db
        self.table_joueurs = self.db.table("players")

    def ajouter_joueur(self, prenom, nom_de_famille, date_de_naissance, sexe, classement):
        """Crée et ajoute un joueur à la base."""
        player = Player(prenom, nom_de_famille, date_de_naissance, sexe, classement)
        self.table_joueurs.insert(player.serialize())
        return player

    def get_joueur_by_id(self, id_joueur):
        """Retourne un joueur par son ID ou None si inexistant."""
        query = Query()
        data = self.table_joueurs.get(query.id == id_joueur)
        if not data:
            return None
        return Player.deserialize(data)

    def liste_joueurs(self):
        """Retourne la liste de tous les joueurs sous forme d'objets Player."""
        return [Player.deserialize(d) for d in self.table_joueurs.all()]

    def modifier_classement(self, id_joueur, nouveau_classement):
        """Met à jour le classement d'un joueur. Retourne True si succès."""
        query = Query()
        data = self.table_joueurs.get(query.id == id_joueur)
        if not data:
            return False
        player = Player.deserialize(data)
        player.classement = int(nouveau_classement)
        self.table_joueurs.update(player.serialize(), query.id == id_joueur)
        return True
