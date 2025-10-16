# Gestion de Tournois - Système Suisse

## Description

Ce projet permet de gérer des tournois d’échecs ou autres compétitions en utilisant le **système suisse** pour la génération des paires.  
Il est développé en **Python**, utilise **TinyDB** pour la persistance des données et offre une interface console pour :  

- Créer et gérer des tournois
- Ajouter des joueurs
- Générer automatiquement les paires de chaque round selon le système suisse
- Saisir les résultats des matchs
- Afficher les tours, matchs et scores
- Calculer les points des joueurs et éviter les répétitions de match

---

## Structure du projet



organisation_tournoi/
├── controllers/
│ ├── player_controller.py
│ └── tournament_controller.py
├── models/
│ ├── match.py
│ ├── round.py
│ └── tournament.py
├── utils/
│ └── swiss_pairing.py
├── views/
│ ├── main_view.py
│ └── tournament_view.py
├── main.py
├── persistence.json
└── README.md


---

## Installation

1. Cloner le projet :

```bash
git clone <URL_DU_PROJET>
cd organisation_tournoi


Installer les dépendances (si nécessaire) :

pip install tinydb


Lancer l’application :

python main.py

Fonctionnalités
Menu Principal

Gestion des tournois

Gestion des joueurs

Affichage des rapports

Sauvegarder l'état du programme

Charger l'état du programme

Quitter

Menu Tournois

Créer un tournoi

Ajouter un joueur à un tournoi

Lister les tournois

Lister rounds et matchs

Générer paires pour un round

Saisir résultats d'un round

Retour

Fonctionnement du système suisse

Premier tour : les joueurs sont triés par classement et divisés en deux moitiés, puis appariés supérieur → inférieur.

Tours suivants : tri des joueurs par points totaux, puis par classement en cas d’égalité.

Les joueurs sont appariés en évitant les matchs déjà joués.

En cas de nombre impair ou impossibilité, un joueur peut avoir un match « bye » (aucun adversaire).

Dépendances

Python 3.8+

TinyDB

Contribution

Forker le projet

Créer une branche : git checkout -b feature/ma-fonctionnalité

Committer vos modifications : git commit -am 'Ajouter une fonctionnalité'

Pousser la branche : git push origin feature/ma-fonctionnalité

Créer une Pull Request

Auteur

Othniel N'guessan