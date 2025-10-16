import uuid
from datetime import datetime
from models.match import Match  # Assure-toi que Match est importé correctement


class Round:
    """Représente un round d'un tournoi avec ses matchs et ses dates."""

    def __init__(self, nom):
        self.id = str(uuid.uuid4())
        self.nom = nom
        self.matchs = []  # Liste de Match instances
        self.date_heure_debut = datetime.now().isoformat()
        self.date_heure_fin = None

    def terminer(self):
        """Marque la fin du round."""
        self.date_heure_fin = datetime.now().isoformat()

    def serialize(self):
        """Retourne un dictionnaire représentant le round."""
        return {
            "id": self.id,
            "nom": self.nom,
            "matchs": [m.serialize() for m in self.matchs],
            "date_heure_debut": self.date_heure_debut,
            "date_heure_fin": self.date_heure_fin,
        }

    @staticmethod
    def deserialize(data):
        """Crée un objet Round à partir d'un dictionnaire sérialisé."""
        r = Round(nom=data["nom"])
        r.id = data["id"]
        r.date_heure_debut = data.get("date_heure_debut")
        r.date_heure_fin = data.get("date_heure_fin")
        # Désérialiser les matchs si présents
        if "matchs" in data and data["matchs"]:
            r.matchs = [Match.deserialize(m) for m in data["matchs"]]
        return r
