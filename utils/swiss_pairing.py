from models.match import Match


def generer_paires_suisse(tournament_controller, tournoi):
    """
    Génère les paires pour un round selon le système suisse.

    Args:
        tournament_controller (TournamentController): contrôleur principal
        tournoi (Tournament): tournoi pour lequel générer les paires

    Returns:
        list[Match]: liste des matchs générés
    """
    # Récupération des joueurs
    joueurs = tournoi.liste_des_joueurs.copy()

    # Calcul des points actuels pour tous les joueurs
    points = tournament_controller.compute_points(tournoi)

    # Premier tour : trier par classement
    if len(tournoi.tours) == 0:
        joueurs_obj = [tournament_controller.joueur_controller.get_joueur_by_id(pid) for pid in joueurs]
        joueurs_obj = sorted(joueurs_obj, key=lambda j: j.classement, reverse=True)
        joueurs = [j.id for j in joueurs_obj]
    else:
        # Tours suivants : trier par points puis par classement
        joueurs_obj = [tournament_controller.joueur_controller.get_joueur_by_id(pid) for pid in joueurs]
        joueurs_obj.sort(key=lambda j: (-points.get(j.id, 0), -j.classement))
        joueurs = [j.id for j in joueurs_obj]

    matchs = []
    remaining = joueurs.copy()

    # Fonction pour vérifier si deux joueurs ont déjà joué
    def deja_joue(j1, j2):
        for r_ser in tournoi.tours:
            for m_ser in r_ser["matchs"]:
                p1, p2 = m_ser[0][0], m_ser[1][0]
                if (j1 == p1 and j2 == p2) or (j1 == p2 and j2 == p1):
                    return True
        return False

    # Génération des paires
    while remaining:
        j1 = remaining.pop(0)
        found = False

        for idx, j2 in enumerate(remaining):
            if not deja_joue(j1, j2):
                match = Match(j1, j2)
                matchs.append(match)
                remaining.pop(idx)
                found = True
                break

        if not found:
            # Aucun adversaire disponible => match avec "bye" (None)
            match = Match(j1, None)
            matchs.append(match)

    return matchs
