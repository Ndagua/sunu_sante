# structures.py
"""
Module de Modélisation des données - Projet SUNU SANTÉ
Responsable : Personne A
"""

# Variables globales pour générer des identifiants uniques
_compteur_id = 0

def generer_id():
    """Génère un identifiant unique incrémenté automatiquement."""
    global _compteur_id
    _compteur_id += 1
    return _compteur_id

def creer_patient(nom, age, sexe):
    """
    Crée et retourne un dictionnaire représentant un patient.
    Note : L'ID est généré automatiquement.
    """
    return {
        "id": generer_id(),
        "nom": nom,
        "age": age,
        "sexe": sexe
    }

def creer_consultation(id_patient, motif, date):
    """
    Crée et retourne un dictionnaire représentant une consultation.
    Note : L'ID est généré automatiquement.
    """
    return {
        "id_consultation": generer_id(),
        "id_patient": id_patient,
        "motif": motif,
        "date": date
    }

# --- FONCTION DE TEST (Demandée dans les livrables) ---
if __name__ == "__main__":
    print("--- Test du module structures.py ---")
    
    # Test création patients
    p1 = creer_patient("Amina Diop", 25, "F")
    p2 = creer_patient("Moussa Ndiaye", 40, "M")
    
    # Test création consultation
    c1 = creer_consultation(p1["id"], "Fièvre", "2026-07-04")
    
    print("Patient 1 :", p1)
    print("Patient 2 :", p2)
    print("Consultation 1 :", c1)
    """
SCHÉMA DES STRUCTURES DE DONNÉES
---------------------------------

[ Patient ]
   ├── id (int, unique)
   ├── nom (str)
   ├── age (int)
   └── sexe (str: 'M' ou 'F')

[ Consultation ]
   ├── id_consultation (int, unique)
   ├── id_patient (int, clé étrangère reliée au Patient)
   ├── motif (str)
   └── date (datetime/str)
"""