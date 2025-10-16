import uuid


class Player:
    """Représente un joueur avec ID unique généré automatiquement."""

    def __init__(self, prenom, nom_de_famille, date_de_naissance, sexe, classement):
        self.id = str(uuid.uuid4())
        self.prenom = prenom
        self.nom_de_famille = nom_de_famille
        self.date_de_naissance = date_de_naissance
        self.sexe = sexe
        self.classement = int(classement)

    def serialize(self):
        """Retourne un dictionnaire représentant le joueur."""
        return {
            "id": self.id,
            "prenom": self.prenom,
            "nom_de_famille": self.nom_de_famille,
            "date_de_naissance": self.date_de_naissance,
            "sexe": self.sexe,
            "classement": self.classement,
        }

    @staticmethod
    def deserialize(data):
        """Crée un objet Player à partir d'un dictionnaire sérialisé."""
        p = Player(
            prenom=data["prenom"],
            nom_de_famille=data["nom_de_famille"],
            date_de_naissance=data["date_de_naissance"],
            sexe=data["sexe"],
            classement=data["classement"],
        )
        p.id = data["id"]
        return p
