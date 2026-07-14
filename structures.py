# structures.py
"""
Module de Modélisation des données - Projet SUNU SANTÉ
Responsable : Personne A (Adapté pour MySQL)

Les identifiants ne sont plus générés manuellement en Python : c'est
MySQL (colonnes AUTO_INCREMENT, voir schema.sql) qui s'en charge
désormais. Ce module ne fait plus que documenter la structure logique
des données utilisées par le reste de l'application.
"""

# =============================================================================
# SCHÉMA DES STRUCTURES DE DONNÉES
# -----------------------------------------------------------------------------
# [ Patient ]  -- table `patients`
#    ├── id (int, AUTO_INCREMENT, clé primaire)
#    ├── nom (str)
#    ├── age (int)
#    └── sexe (str: 'M' ou 'F')
#
# [ Consultation ]  -- table `consultations`
#    ├── id_consultation (int, AUTO_INCREMENT, clé primaire)
#    ├── id_patient (int, clé étrangère -> patients.id)
#    ├── motif (str)
#    └── date (datetime)
# =============================================================================
