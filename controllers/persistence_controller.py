# controllers/persistence_controller.py
import os
import shutil
from tinydb import TinyDB


class PersistenceController:
    def __init__(self, chemin_db='db.json'):
        self.chemin_db = chemin_db
        self.db = TinyDB(chemin_db)
        self.tables = {
            'joueurs': self.db.table('joueurs'),
            'tournois': self.db.table('tournois'),
        }

    def sauvegarder(self, backup_file='db_backup.json'):
        """Crée une copie de sauvegarde du fichier de base de données."""
        self.db.close()  # s'assurer que tout est écrit
        shutil.copy(self.chemin_db, backup_file)
        # réouvrir la DB pour continuer à travailler
        self.db = TinyDB(self.chemin_db)
        print(f"Sauvegarde effectuée dans {backup_file}.")

    def charger(self, backup_file='db_backup.json'):
        """Restaure la base de données à partir du fichier de sauvegarde."""
        if os.path.exists(backup_file):
            self.db.close()
            shutil.copy(backup_file, self.chemin_db)
            self.db = TinyDB(self.chemin_db)
            self.tables = {
                'joueurs': self.db.table('joueurs'),
                'tournois': self.db.table('tournois'),
            }
            print(f"Base de données restaurée depuis {backup_file}.")
        else:
            print(f"Aucun fichier de sauvegarde trouvé à {backup_file}.")
