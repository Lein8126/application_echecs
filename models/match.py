class Match:
    """
    Représente un match entre deux joueurs.

    On stocke un match comme un tuple de deux listes :
    [ [player_id, score], [player_id, score] ]
    """

    def __init__(self, joueur1_id, joueur2_id, score1=0.0, score2=0.0):
        self.joueur1_id = joueur1_id
        self.joueur2_id = joueur2_id
        self.score_joueur1 = float(score1)
        self.score_joueur2 = float(score2)

    def serialize(self):
        """Retourne le match sous forme sérialisée (liste de listes)."""
        return [
            [self.joueur1_id, self.score_joueur1],
            [self.joueur2_id, self.score_joueur2],
        ]

    @staticmethod
    def deserialize(data):
        """Crée un objet Match à partir d'une structure sérialisée."""
        joueur1_id, score1 = data[0][0], data[0][1]
        joueur2_id, score2 = data[1][0], data[1][1]
        return Match(joueur1_id, joueur2_id, score1, score2)
