# controllers/tournament_controller.py

from tinydb import Query
from models.match import Match
from models.round import Round
from models.tournament import Tournament
from utils.swiss_pairing import generer_paires_suisse


class TournamentController:
    """Contrôleur pour gérer les tournois, rounds et joueurs associés."""

    def __init__(self, persistence):
        self.db = persistence.db
        self.table_tournois = self.db.table("tournois")
        self.joueur_controller = None  # injecté après création (voir MainView)

    # ---------------- Gestion tournoi ----------------
    def creer_tournoi(self, nom, lieu, date, controle_du_temps, nombre_de_tours=4):
        tournoi = Tournament(nom, lieu, date, controle_du_temps, "", nombre_de_tours)
        self.table_tournois.insert(tournoi.serialize())
        return tournoi

    def liste_tournois(self):
        return [Tournament.deserialize(t) for t in self.table_tournois.all()]

    def get_tournoi_by_id(self, id_tournoi):
        query = Query()
        data = self.table_tournois.get(query.id == id_tournoi)
        if not data:
            return None
        return Tournament.deserialize(data)

    def mettre_a_jour_tournoi(self, tournoi: Tournament):
        query = Query()
        self.table_tournois.update(tournoi.serialize(), query.id == tournoi.id)

    # ---------------- Gestion joueurs ----------------
    def ajouter_joueur_a_tournoi(self, id_tournoi, id_joueur):
        tournoi = self.get_tournoi_by_id(id_tournoi)
        if not tournoi:
            return False
        if id_joueur in tournoi.liste_des_joueurs:
            return False
        tournoi.liste_des_joueurs.append(id_joueur)
        self.mettre_a_jour_tournoi(tournoi)
        return True

    # ---------------- Gestion rounds ----------------
    def generer_round(self, id_tournoi):
        tournoi = self.get_tournoi_by_id(id_tournoi)
        if not tournoi:
            return None

        matchs = generer_paires_suisse(self, tournoi)
        round_obj = Round(f"Round {len(tournoi.tours) + 1}")
        round_obj.matchs = matchs
        tournoi.tours.append(round_obj.serialize())
        self.mettre_a_jour_tournoi(tournoi)
        return round_obj

    def saisir_resultats(self, id_tournoi, round_index, scores):
        tournoi = self.get_tournoi_by_id(id_tournoi)
        if not tournoi:
            print("Tournoi introuvable.")
            return False

        if round_index < 0 or round_index >= len(tournoi.tours):
            print("Round invalide.")
            return False

        serialized_round = tournoi.tours[round_index]
        matchs_serialized = serialized_round["matchs"]

        if len(scores) != len(matchs_serialized):
            print("Nombre de scores incorrect.")
            return False

        # Mise à jour des scores
        for i, m_ser in enumerate(matchs_serialized):
            s1, s2 = scores[i]
            m_ser[0][1] = float(s1)
            if m_ser[1][0]:  # joueur 2 peut être None
                m_ser[1][1] = float(s2)

        # Désérialisation du round et mise à jour des objets Match
        round_obj = Round.deserialize(serialized_round)
        round_obj.matchs = [Match.deserialize(m) for m in matchs_serialized]
        round_obj.terminer()

        # Sérialisation et sauvegarde
        tournoi.tours[round_index] = round_obj.serialize()
        self.mettre_a_jour_tournoi(tournoi)
        print(f"Résultats du Round {round_index+1} sauvegardés.")
        return True

    # ---------------- Calcul points ----------------
    def compute_points(self, tournoi: Tournament):
        points = {pid: 0.0 for pid in tournoi.liste_des_joueurs}
        for r_ser in tournoi.tours:
            for m_ser in r_ser["matchs"]:
                p1, s1 = m_ser[0][0], float(m_ser[0][1])
                points[p1] = points.get(p1, 0.0) + s1
                if m_ser[1][0]:
                    p2, s2 = m_ser[1][0], float(m_ser[1][1])
                    points[p2] = points.get(p2, 0.0) + s2
        return points

    # ---------------- Rapports ----------------
    def lister_joueurs(self, alpha=True):
        if not self.joueur_controller:
            return []
        joueurs = self.joueur_controller.liste_joueurs()
        if alpha:
            joueurs.sort(key=lambda j: j.nom_de_famille)
        else:
            joueurs.sort(key=lambda j: j.classement, reverse=True)
        return joueurs

    def lister_joueurs_tournoi(self, id_tournoi, alpha=True):
        tournoi = self.get_tournoi_by_id(id_tournoi)
        if not tournoi or not self.joueur_controller:
            return []
        joueurs = [self.joueur_controller.get_joueur_by_id(pid) for pid in tournoi.liste_des_joueurs]
        joueurs = [j for j in joueurs if j is not None]
        if alpha:
            joueurs.sort(key=lambda j: j.nom_de_famille)
        else:
            joueurs.sort(key=lambda j: j.classement, reverse=True)
        return joueurs

    def lister_rounds_tournoi(self, id_tournoi):
        tournoi = self.get_tournoi_by_id(id_tournoi)
        if not tournoi:
            return []
        return tournoi.tours

    def lister_matchs_tournoi(self, id_tournoi):
        rounds_list = self.lister_rounds_tournoi(id_tournoi)
        matchs_affichage = []

        for r_ser in rounds_list:
            for m_ser in r_ser["matchs"]:
                joueur1 = self.joueur_controller.get_joueur_by_id(m_ser[0][0])
                joueur2 = self.joueur_controller.get_joueur_by_id(m_ser[1][0]) if m_ser[1][0] else None

                if joueur1:
                    nom1 = f"{joueur1.nom_de_famille} {joueur1.prenom}"
                else:
                    nom1 = f"ID {m_ser[0][0]}"
                if joueur2:
                    nom2 = f"{joueur2.nom_de_famille} {joueur2.prenom}"
                else:
                    nom2 = "Libre"

                matchs_affichage.append({
                    "joueur1": nom1,
                    "score1": m_ser[0][1],
                    "joueur2": nom2,
                    "score2": m_ser[1][1] if m_ser[1][0] else None
                })

        return matchs_affichage
