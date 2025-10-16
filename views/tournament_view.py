# views/tournament_view.py

from datetime import datetime
from controllers.player_controller import PlayerController
from controllers.tournament_controller import TournamentController


class TournamentView:
    """Interface pour la gestion des tournois"""

    def __init__(self, persistence):
        self.tournament_controller = TournamentController(persistence)
        self.player_controller = PlayerController(persistence)
        # injection du player controller pour le tournoi
        self.tournament_controller.joueur_controller = self.player_controller

    def menu(self):
        """Affiche le menu tournois et gère les choix"""
        while True:
            print("\n--- Menu Tournois ---")
            print("1. Créer un tournoi")
            print("2. Ajouter un joueur à un tournoi")
            print("3. Lister les tournois")
            print("4. Lister rounds et matchs")
            print("5. Générer paires pour un round")
            print("6. Saisir résultats d'un round")
            print("7. Retour")
            choix = input("Choix : ")

            if choix == '1':
                self.creer_tournoi()
            elif choix == '2':
                self.ajouter_joueur()
            elif choix == '3':
                self.lister_tournois()
            elif choix == '4':
                self.lister_rounds()
            elif choix == '5':
                self.generer_round()
            elif choix == '6':
                self.saisir_resultats()
            elif choix == '7':
                break
            else:
                print("Choix invalide.")

    # ---------------- Création et ajout ----------------
    def creer_tournoi(self):
        nom = input("Nom du tournoi : ")
        lieu = input("Lieu : ")
        date = input("Date (YYYY-MM-DD) : ")
        controle = input("Contrôle du temps (bullet/blitz/rapide) : ")
        nb = input("Nombre de tours (défaut 4) : ") or 4
        self.tournament_controller.creer_tournoi(nom, lieu, date, controle, int(nb))
        print("Tournoi créé !")

    def ajouter_joueur(self):
        id_t = input("ID du tournoi : ")
        id_j = input("ID du joueur : ")
        ok = self.tournament_controller.ajouter_joueur_a_tournoi(id_t, id_j)
        print("Joueur ajouté !" if ok else "Échec : tournoi ou joueur non trouvé / déjà présent.")

    # ---------------- Affichage ----------------
    def lister_tournois(self):
        for t in self.tournament_controller.liste_tournois():
            print(f"{t.nom} | {t.lieu} | {t.date} | ID : {t.id}")

    def lister_rounds(self):
        id_t = input("ID du tournoi : ")
        t = self.tournament_controller.get_tournoi_by_id(id_t)
        if not t:
            print("Tournoi introuvable.")
            return

        for idx, r_ser in enumerate(t.tours):
            print(f"\nRound {idx+1} | Début : {r_ser.get('date_heure_debut')} | Fin : {r_ser.get('date_heure_fin')}")
            for m_ser in r_ser["matchs"]:
                joueur1 = self.player_controller.get_joueur_by_id(m_ser[0][0])
                joueur2 = self.player_controller.get_joueur_by_id(m_ser[1][0]) if m_ser[1][0] else None

                nom1 = f"{joueur1.nom_de_famille} {joueur1.prenom}" if joueur1 else f"ID {m_ser[0][0]}"
                nom2 = f"{joueur2.nom_de_famille} {joueur2.prenom}" if joueur2 else "Libre"
                score1 = m_ser[0][1]
                score2 = m_ser[1][1] if m_ser[1][0] else None

                print(f" - {nom1} ({score1}) vs {nom2} ({score2})")

    # ---------------- Round ----------------
    def generer_round(self):
        id_t = input("ID du tournoi : ")
        r = self.tournament_controller.generer_round(id_t)
        if r:
            print(f"{r.nom} généré avec {len(r.matchs)} matchs !")
        else:
            print("Erreur : tournoi introuvable ou aucun joueur disponible.")

    # ---------------- Résultats ----------------
    def saisir_resultats(self):
        id_t = input("ID du tournoi : ")
        try:
            idx = int(input("Index du round (0 pour premier) : "))
        except ValueError:
            print("Index invalide.")
            return

        t = self.tournament_controller.get_tournoi_by_id(id_t)
        if not t or idx < 0 or idx >= len(t.tours):
            print("Tournoi ou round introuvable.")
            return

        r_ser = t.tours[idx]
        scores = []
        for i, m_ser in enumerate(r_ser["matchs"]):
            joueur1 = self.player_controller.get_joueur_by_id(m_ser[0][0])
            joueur2 = self.player_controller.get_joueur_by_id(m_ser[1][0]) if m_ser[1][0] else None

            nom1 = f"{joueur1.nom_de_famille} {joueur1.prenom}" if joueur1 else f"ID {m_ser[0][0]}"
            nom2 = f"{joueur2.nom_de_famille} {joueur2.prenom}" if joueur2 else "Libre"
            print(f"Match {i+1}: {nom1} vs {nom2}")

            if not joueur2:
                print(" - Joueur libre, aucun score à saisir.")
                scores.append((0.0, 0.0))
                continue

            res = input("Résultat (1=J1 gagne, 2=J2 gagne, N=nul) : ").strip().upper()
            if res == '1':
                scores.append((1.0, 0.0))
            elif res == '2':
                scores.append((0.0, 1.0))
            else:
                scores.append((0.5, 0.5))

        ok = self.tournament_controller.saisir_resultats(id_t, idx, scores)
        if ok:
            r_ser["date_heure_fin"] = datetime.now().isoformat()
            self.tournament_controller.mettre_a_jour_tournoi(t)
            print("Scores enregistrés et round marqué comme terminé.")
        else:
            print("Erreur lors de la sauvegarde des scores.")
