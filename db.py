# =============================================================================
# SUNU SANTÉ — Connexion à la base de données
# Fichier : db.py
# Rôle : Centraliser la connexion MySQL utilisée par tous les autres modules.
# =============================================================================
import mysql.connector
from mysql.connector import Error

# -----------------------------------------------------------------------------
# Paramètres de connexion — à adapter si besoin.
# Valeurs par défaut adaptées à une installation XAMPP / WAMP en local.
# -----------------------------------------------------------------------------
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",       # Utilisateur MySQL par défaut sous XAMPP/WAMP
    "password": "",       # Mot de passe vide par défaut sous XAMPP/WAMP
    "database": "sunu_sante",
}


def get_connection():
    """
    Ouvre et retourne une nouvelle connexion MySQL, ou None en cas d'échec.
    Chaque fonction appelante est responsable de fermer la connexion
    (conn.close()) une fois son travail terminé.
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print("\n❌ Impossible de se connecter à la base de données MySQL.")
        print(f"   Détail : {e}")
        print("   Vérifiez que XAMPP/WAMP (MySQL) est démarré et que la base "
              "'sunu_sante' existe (voir schema.sql).\n")
        return None


def tester_connexion():
    """Petite fonction utilitaire pour vérifier rapidement la connexion."""
    conn = get_connection()
    if conn is not None and conn.is_connected():
        print("✅ Connexion à MySQL réussie.")
        conn.close()
        return True
    return False


if __name__ == "__main__":
    tester_connexion()
