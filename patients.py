# =============================================================================
# SUNU SANTÉ — Module de gestion des patients
# Fichier : patients.py
# Rôle : Ajouter, afficher, compter et rechercher des patients dans MySQL.
# =============================================================================
from db import get_connection


def ajouter_patient():
    """Saisie interactive d'un nouveau patient, puis insertion en base."""
    while True:
        nom = input("Nom complet : ").strip()
        if nom == "":
            print("Erreur : le nom ne peut pas être vide.")
        else:
            break

    while True:
        try:
            age = int(input("Âge : "))
            if age < 0:
                print("Erreur : l'âge ne peut pas être négatif.")
            else:
                break
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")

    while True:
        sexe = input("Sexe (M/F) : ").upper().strip()
        if sexe in ["M", "F"]:
            break
        else:
            print("Erreur : le sexe doit être M ou F.")

    conn = get_connection()
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO patients (nom, age, sexe) VALUES (%s, %s, %s)",
            (nom, age, sexe)
        )
        conn.commit()
        print(f"Patient ajouté avec succès (ID {cursor.lastrowid}).\n")
        cursor.close()
    except Exception as e:
        print(f"⚠ Erreur lors de l'ajout du patient : {e}")
    finally:
        conn.close()


def afficher_patients():
    """Affiche tous les patients enregistrés dans MySQL."""
    conn = get_connection()
    if conn is None:
        return
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nom, age, sexe FROM patients ORDER BY id")
        patients = cursor.fetchall()
        cursor.close()
    except Exception as e:
        print(f"⚠ Erreur lors de la lecture des patients : {e}")
        conn.close()
        return
    conn.close()

    if not patients:
        print("Aucun patient enregistré.")
        return

    print("\n================ LISTE DES PATIENTS ================")
    print(f"{'ID':<5} {'Nom':<25} {'Âge':<6} {'Sexe'}")
    print("-" * 50)
    for p in patients:
        print(f"{p['id']:<5} {p['nom']:<25} {p['age']:<6} {p['sexe']}")
    print("====================================================")


def compter_patients():
    """Retourne le nombre total de patients enregistrés dans MySQL."""
    conn = get_connection()
    if conn is None:
        return 0
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM patients")
        total = cursor.fetchone()[0]
        cursor.close()
        return total
    except Exception as e:
        print(f"⚠ Erreur lors du comptage des patients : {e}")
        return 0
    finally:
        conn.close()


def rechercher_patient(nom):
    """Recherche un patient dont le nom contient la chaîne donnée."""
    conn = get_connection()
    if conn is None:
        return "Patient non trouvé."
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nom, age, sexe FROM patients WHERE nom LIKE %s LIMIT 1",
            (f"%{nom}%",)
        )
        resultat = cursor.fetchone()
        cursor.close()
    except Exception as e:
        print(f"⚠ Erreur lors de la recherche : {e}")
        return "Patient non trouvé."
    finally:
        conn.close()

    return resultat if resultat else "Patient non trouvé."


def menu_patients(liste_partagee=None):
    """
    Menu interactif de gestion des patients.
    Le paramètre `liste_partagee` est conservé pour compatibilité avec
    l'ancien appel depuis main.py, mais n'est plus utilisé : les données
    viennent désormais de MySQL.
    """
    while True:
        print("\n========== GESTION DES PATIENTS ==========")
        print("1. Ajouter un patient")
        print("2. Afficher les patients")
        print("3. Compter les patients")
        print("4. Rechercher un patient")
        print("5. Retour au menu principal")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_patient()
        elif choix == "2":
            afficher_patients()
        elif choix == "3":
            print("Nombre total de patients :", compter_patients())
        elif choix == "4":
            nom = input("Entrez le nom du patient : ").strip()
            resultat = rechercher_patient(nom)
            if isinstance(resultat, dict):
                print("\n===== PATIENT TROUVÉ =====")
                print("ID   :", resultat["id"])
                print("Nom  :", resultat["nom"])
                print("Âge  :", resultat["age"])
                print("Sexe :", resultat["sexe"])
            else:
                print(resultat)
        elif choix == "5":
            break
        else:
            print("Erreur : choisissez un numéro entre 1 et 5.")


if __name__ == "__main__":
    menu_patients()
