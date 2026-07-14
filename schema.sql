-- =============================================================================
-- SUNU SANTÉ — Schéma de la base de données
-- À exécuter une seule fois (via phpMyAdmin ou la commande mysql en CLI)
-- =============================================================================

CREATE DATABASE IF NOT EXISTS sunu_sante
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE sunu_sante;

-- -----------------------------------------------------------------------------
-- Table des patients
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS patients (
    id    INT AUTO_INCREMENT PRIMARY KEY,
    nom   VARCHAR(255) NOT NULL,
    age   INT NOT NULL,
    sexe  ENUM('M', 'F') NOT NULL
) ENGINE=InnoDB;

-- -----------------------------------------------------------------------------
-- Table des consultations (reliée à un patient via id_patient)
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS consultations (
    id_consultation INT AUTO_INCREMENT PRIMARY KEY,
    id_patient      INT NOT NULL,
    motif           VARCHAR(255) NOT NULL,
    date            DATETIME NOT NULL,
    CONSTRAINT fk_consultation_patient
        FOREIGN KEY (id_patient) REFERENCES patients(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;
