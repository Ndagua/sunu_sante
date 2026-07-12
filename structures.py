# structures.py
"""
Module de Modélisation des données - Projet SUNU SANTÉ
Responsable : Personne A (Mis à jour avec compteurs distincts)
"""

# Deux variables globales distinctes pour chaque entité
_compteur_patient_id = 0
_compteur_consultation_id = 0

def generer_id_patient():
    """Génère un identifiant unique incrémenté automatiquement pour les patients."""
    global _compteur_patient_id
    _compteur_patient_id += 1
    return _compteur_patient_id

def generer_id_consultation():
    """Génère un identifiant unique incrémenté automatiquement pour les consultations."""
    global _compteur_consultation_id
    _compteur_consultation_id += 1
    return _compteur_consultation_id

def creer_patient(nom, age, sexe):
    """
    Crée et retourne un dictionnaire représentant un patient.
    Note : L'ID patient est indépendant.
    """
    return {
        "id": generer_id_patient(),
        "nom": nom,
        "age": age,
        "sexe": sexe
    }

def creer_consultation(id_patient, motif, date):
    """
    Crée et retourne un dictionnaire représentant une consultation.
    Note : L'ID consultation est indépendant.
    """
    return {
        "id_consultation": generer_id_consultation(),
        "id_patient": id_patient,
        "motif": motif,
        "date": date
    }

# --- FONCTION DE TEST CORRIGÉE ---
if _name_ == "_main_":
    print("--- Test du module structures.py (Compteurs Séparés) ---")
    
    # Test création patients (Devraient avoir les IDs 1 et 2)
    p1 = creer_patient("Amina Diop", 25, "F")
    p2 = creer_patient("Moussa Ndiaye", 40, "M")
    
    # Test création consultation (Devrait avoir l'ID 1 et non 3)
    c1 = creer_consultation(p1["id"], "Fièvre", "2026-07-04")
    
    print("Patient 1 :", p1)
    print("Patient 2 :", p2)
    print("Consultation 1 :", c1)
    
"""
SCHÉMA DES STRUCTURES DE DONNÉES (Mis à jour)
---------------------------------

[ Patient ]
   ├── id (int, unique de 1 à N)
   ├── nom (str)
   ├── age (int)
   └── sexe (str: 'M' ou 'F')

[ Consultation ]
   ├── id_consultation (int, unique de 1 à N)
   ├── id_patient (int, clé étrangère reliée au Patient)
   ├── motif (str)
   └── date (datetime/str)
"""
