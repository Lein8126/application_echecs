# views/player_view.py

from controllers.player_controller import PlayerController


class PlayerView:
    """Interface pour gérer les joueurs"""

    def __init__(self, persistence):
        self.player_controller = PlayerController(persistence)

    def menu(self):
        """Affiche le menu joueur et gère les choix"""
        while True:
            print("\n--- Menu Joueurs ---")
            print("1. Ajouter un joueur")
            print("2. Lister tous les joueurs (A-Z)")
            print("3. Lister tous les joueurs (par classement)")
            print("4. Modifier classement d'un joueur")
            print("5. Retour")
            choix = input("Choix : ")

            if choix == '1':
                self.ajouter_joueur()
            elif choix == '2':
                self.lister_joueurs(alpha=True)
            elif choix == '3':
                self.lister_joueurs(alpha=False)
            elif choix == '4':
                self.modifier_classement()
            elif choix == '5':
                break
            else:
                print("Choix invalide.")

    def ajouter_joueur(self):
        """Ajoute un joueur via l'interface"""
        prenom = input("Prénom : ")
        nom = input("Nom de famille : ")
        dob = input("Date de naissance (YYYY-MM-DD) : ")
        sexe = input("Sexe (M/F) : ")
        classement = input("Classement (entier positif) : ")
        try:
            joueur = self.player_controller.ajouter_joueur(
                prenom, nom, dob, sexe, int(classement)
            )
            print(f"Joueur ajouté. ID: {joueur.id}")
        except Exception:
            print("Erreur lors de la création du joueur.")

    def lister_joueurs(self, alpha=True):
        """Liste tous les joueurs avec tri optionnel"""
        joueurs = self.player_controller.liste_joueurs()
        if alpha:
            joueurs.sort(key=lambda j: j.nom_de_famille)
        else:
            joueurs.sort(key=lambda j: j.classement, reverse=True)

        for j in joueurs:
            print(
                f"{j.nom_de_famille} {j.prenom} | Classement: {j.classement} | ID: {j.id}"
            )

    def modifier_classement(self):
        """Modifie le classement d'un joueur par son ID"""
        id_j = input("ID du joueur : ")
        try:
            new_classement = int(input("Nouveau classement : "))
        except ValueError:
            print("Classement invalide.")
            return

        ok = self.player_controller.modifier_classement(id_j, new_classement)
        print("Classement mis à jour." if ok else "Joueur introuvable.")
