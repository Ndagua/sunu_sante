# =============================================================================
# SUNU SANTÉ — Module de gestion des consultations
# Fichier : consultations.py
# Rôle : Enregistrer et consulter les consultations dans MySQL, reliées
#        aux patients de la table `patients`.
# =============================================================================
from datetime import datetime
from db import get_connection


# -----------------------------------------------------------------------------
# Fonction 1 : Enregistrer une consultation
# -----------------------------------------------------------------------------

def enregistrer_consultation():
    """
    Crée une nouvelle consultation pour un patient existant et l'insère
    dans la table `consultations`.
    """
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nom, age, sexe FROM patients ORDER BY id")
        patients = cursor.fetchall()

        if not patients:
            print("\n⚠  Aucun patient enregistré. Veuillez d'abord ajouter un patient.\n")
            cursor.close()
            return

        print("\n" + "=" * 50)
        print("       ENREGISTREMENT D'UNE CONSULTATION")
        print("=" * 50)
        print("\nPatients disponibles :")
        print(f"  {'ID':<6} {'Nom':<20} {'Âge':<6} {'Sexe'}")
        print("  " + "-" * 38)
        for p in patients:
            print(f"  {p['id']:<6} {p['nom']:<20} {p['age']:<6} {p['sexe']}")

        # --- Demander l'ID du patient ---
        while True:
            saisie = input("\nEntrez l'ID du patient : ").strip()
            if not saisie.isdigit():
                print("⚠  Veuillez entrer un nombre entier.")
                continue
            id_patient = int(saisie)

            patient_trouve = next((p for p in patients if p["id"] == id_patient), None)
            if patient_trouve is None:
                print(f"⚠  Aucun patient avec l'ID {id_patient}. Réessayez.")
            else:
                break

        # --- Saisir le motif de consultation ---
        while True:
            motif = input("Motif de consultation : ").strip()
            if motif == "":
                print("⚠  Le motif ne peut pas être vide.")
            else:
                break

        # --- Horodatage automatique ---
        date_heure = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute(
            "INSERT INTO consultations (id_patient, motif, date) VALUES (%s, %s, %s)",
            (id_patient, motif, date_heure)
        )
        conn.commit()
        cursor.close()

        print(f"\n✅ Consultation enregistrée avec succès le {date_heure}.")
        print("=" * 50 + "\n")

    except Exception as e:
        print(f"⚠ Erreur lors de l'enregistrement de la consultation : {e}")
    finally:
        conn.close()


# -----------------------------------------------------------------------------
# Fonction 2 : Afficher toutes les consultations
# -----------------------------------------------------------------------------

def afficher_consultations():
    """Affiche toutes les consultations enregistrées (jointes aux patients)."""
    conn = get_connection()
    if conn is None:
        return

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT c.id_consultation, c.motif, c.date, p.nom AS nom_patient
            FROM consultations c
            JOIN patients p ON c.id_patient = p.id
            ORDER BY c.id_consultation
        """)
        consultations = cursor.fetchall()
        cursor.close()
    except Exception as e:
        print(f"⚠ Erreur lors de la lecture des consultations : {e}")
        conn.close()
        return
    conn.close()

    print("\n" + "=" * 70)
    print("               LISTE DE TOUTES LES CONSULTATIONS")
    print("=" * 70)

    if not consultations:
        print("  Aucune consultation enregistrée pour le moment.")
        print("=" * 70 + "\n")
        return

    print(f"  {'ID':<5} {'Patient':<20} {'Motif':<25} {'Date & Heure'}")
    print("  " + "-" * 66)

    for c in consultations:
        print(
            f"  {c['id_consultation']:<5} "
            f"{c.get('nom_patient', 'Inconnu'):<20} "
            f"{c['motif']:<25} "
            f"{c['date']}"
        )

    print("=" * 70)
    print(f"  Total : {len(consultations)} consultation(s) enregistrée(s).")
    print("=" * 70 + "\n")


# -----------------------------------------------------------------------------
# Fonction 3 : Historique d'un patient donné
# -----------------------------------------------------------------------------

def consultations_par_patient(id_patient):
    """Affiche toutes les consultations d'un patient identifié par son ID."""
    conn = get_connection()
    if conn is None:
        return []

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT nom FROM patients WHERE id = %s", (id_patient,))
        patient = cursor.fetchone()

        cursor.execute(
            """
            SELECT id_consultation, motif, date
            FROM consultations
            WHERE id_patient = %s
            ORDER BY id_consultation
            """,
            (id_patient,)
        )
        historique = cursor.fetchall()
        cursor.close()
    except Exception as e:
        print(f"⚠ Erreur lors de la lecture de l'historique : {e}")
        conn.close()
        return []
    conn.close()

    print("\n" + "=" * 60)
    print(f"   HISTORIQUE DES CONSULTATIONS — Patient ID {id_patient}")
    print("=" * 60)

    if patient is None:
        print(f"  Aucun patient avec l'ID {id_patient}.")
        print("=" * 60 + "\n")
        return []

    if not historique:
        print(f"  Aucune consultation trouvée pour le patient ID {id_patient}.")
        print("=" * 60 + "\n")
        return historique

    print(f"  Patient : {patient['nom']}  |  {len(historique)} consultation(s)\n")
    print(f"  {'#':<5} {'Motif':<30} {'Date & Heure'}")
    print("  " + "-" * 54)

    for i, c in enumerate(historique, start=1):
        print(f"  {i:<5} {c['motif']:<30} {c['date']}")

    print("=" * 60 + "\n")
    return historique
