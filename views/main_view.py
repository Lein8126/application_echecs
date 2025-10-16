# views/main_view.py

from views.player_view import PlayerView
from views.report_view import ReportView
from views.tournament_view import TournamentView


class MainView:
    """Interface principale du programme"""

    def __init__(self, persistence_controller):
        self.persistence_controller = persistence_controller
        self.tournament_view = TournamentView(persistence_controller)
        self.player_view = PlayerView(persistence_controller)
        self.report_view = ReportView(persistence_controller)

    def menu_principal(self):
        """Affiche le menu principal et gère les choix de l'utilisateur"""
        while True:
            print("\n--- Menu Principal ---")
            print("1. Gestion des tournois")
            print("2. Gestion des joueurs")
            print("3. Affichage des rapports")
            print("4. Sauvegarder l'état du programme")
            print("5. Charger l'état du programme")
            print("6. Quitter")

            choix = input("Choix : ")

            if choix == '1':
                self.tournament_view.menu()
            elif choix == '2':
                self.player_view.menu()
            elif choix == '3':
                self.report_view.menu()
            elif choix == '4':
                self.sauvegarder_etat()
            elif choix == '5':
                self.charger_etat()
            elif choix == '6':
                print("Au revoir !")
                break
            else:
                print("Choix invalide, réessayez.")

    # ---------------- Méthodes pour fonctionnalités globales ----------------

    def sauvegarder_etat(self):
        """Sauvegarde l'état de l'application"""
        self.persistence_controller.sauvegarder()
        print("État sauvegardé !")

    def charger_etat(self):
        """Charge l'état de l'application depuis la sauvegarde"""
        self.persistence_controller.charger()
        print("État chargé !")
