import uuid


class Tournament:
    """Représente un tournoi avec ses joueurs, tours et informations générales."""

    def __init__(
        self,
        nom,
        lieu,
        date,
        controle_du_temps,
        description="",
        nombre_de_tours=4,
    ):
        self.id = str(uuid.uuid4())
        self.nom = nom
        self.lieu = lieu
        self.date = date
        self.nombre_de_tours = int(nombre_de_tours)
        self.liste_des_joueurs = []  # IDs des joueurs
        self.tours = []  # liste de rounds sérialisés
        self.controle_du_temps = controle_du_temps
        self.description = description

    def serialize(self):
        """Retourne un dictionnaire représentant le tournoi."""
        return {
            "id": self.id,
            "nom": self.nom,
            "lieu": self.lieu,
            "date": self.date,
            "nombre_de_tours": self.nombre_de_tours,
            "liste_des_joueurs": self.liste_des_joueurs,
            "tours": self.tours,
            "controle_du_temps": self.controle_du_temps,
            "description": self.description,
        }

    @staticmethod
    def deserialize(data):
        """Crée un objet Tournament à partir d'un dictionnaire sérialisé."""
        t = Tournament(
            nom=data["nom"],
            lieu=data["lieu"],
            date=data["date"],
            controle_du_temps=data.get("controle_du_temps", ""),
            description=data.get("description", ""),
            nombre_de_tours=data.get("nombre_de_tours", 4),
        )
        t.id = data["id"]
        t.liste_des_joueurs = data.get("liste_des_joueurs", [])
        t.tours = data.get("tours", [])
        return t
