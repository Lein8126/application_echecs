# main.py

from controllers.persistence_controller import PersistenceController
from views.main_view import MainView


def main():
    """Point d'entrée de l'application : initialise la persistence et le menu."""
    persistence = PersistenceController("db.json")
    app = MainView(persistence)
    app.menu_principal()


if __name__ == "__main__":
    main()
