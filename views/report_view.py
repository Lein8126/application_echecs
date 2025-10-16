# views/report_view.py

from controllers.report_controller import ReportController


class ReportView:
    """Interface pour l'affichage des rapports"""

    def __init__(self, persistence_controller):
        self.report_controller = ReportController(persistence_controller)

    def menu(self):
        """Affiche le menu des rapports et gère les choix"""
        while True:
            print("\n--- Menu Rapports ---")
            print("1. Liste de tous les joueurs (ordre alphabétique)")
            print("2. Liste de tous les joueurs (ordre de classement)")
            print("3. Liste de tous les tournois")
            print("4. Liste des joueurs d’un tournoi")
            print("5. Retour")
            choix = input("Choix : ")

            if choix == '1':
                self.afficher_joueurs('alpha')
            elif choix == '2':
                self.afficher_joueurs('classement')
            elif choix == '3':
                self.afficher_tournois()
            elif choix == '4':
                self.afficher_joueurs_tournoi()
            elif choix == '5':
                break
            else:
                print("Choix invalide.")

    def afficher_joueurs(self, ordre):
        """Affiche tous les joueurs selon l'ordre choisi"""
        joueurs = self.report_controller.lister_joueurs(ordre)
        print("\n--- Liste des joueurs ---")
        for j in joueurs:
            print(
                f"ID: {j.id} | {j.nom_de_famille} {j.prenom} - Classement : {j.classement}"
            )

    def afficher_tournois(self):
        """Affiche la liste des tournois avec leurs IDs"""
        tournois = self.report_controller.lister_tournois()
        print("\n--- Liste des tournois ---")
        for t in tournois:
            print(f"ID: {t.id} | {t.nom} | {t.lieu} | {t.date}")

    def afficher_joueurs_tournoi(self):
        """Affiche les joueurs d'un tournoi donné par ID"""
        id_tournoi = input("ID du tournoi : ")
        ordre = input("Ordre (alpha/classement) : ").strip().lower()
        if ordre not in ['alpha', 'classement']:
            ordre = 'alpha'

        joueurs = self.report_controller.lister_joueurs_tournoi(id_tournoi, ordre)
        if not joueurs:
            print("Aucun joueur trouvé pour ce tournoi ou tournoi introuvable.")
            return

        print(f"\n--- Joueurs du tournoi {id_tournoi} ---")
        for j in joueurs:
            print(
                f"ID: {j.id} | {j.nom_de_famille} {j.prenom} - Classement : {j.classement}"
            )
