# Générateur d'Emploi du Temps pour Collèges Marocains

Ce dépôt présente les **résultats d'expérimentations** d'un générateur automatique d'emplois du temps basé sur la programmation par contraintes (OR‑Tools CP‑SAT).

> ⚠️ **Note** : le code du solveur (`timetable_solver.py`) et l'application Streamlit (`app.py`) ne sont **pas inclus** dans ce dépôt public. Seuls le script d'exécution en lot et les résultats produits sont partagés.

---

## Contenu du dépôt

| Élément | Description |
|---------|-------------|
| `batch_run.py` | Script Python qui exécute les scénarios S1 à S7 et sauvegarde les résultats dans `experiences/`. |
| `experiences/` | Dossier contenant, pour chaque scénario, les emplois du temps des classes, des enseignants et des salles au format CSV, ainsi que les métriques et les modèles CP‑SAT. |

---

## Scénarios expérimentaux

| Scénario | Classes 1AC | Classes 2AC | Classes 3AC | Total classes | Salles disponibles |
|----------|-------------|-------------|-------------|---------------|-------------------|
| S1       | 3           | 3           | 3           | 9             | 8                 |
| S2       | 4           | 4           | 4           | 12            | 12                |
| S3       | 5           | 5           | 5           | 15            | 17                |
| S4       | 6           | 6           | 6           | 18            | 23                |
| S5       | 8           | 8           | 8           | 24            | 31                |
| S6       | 9           | 9           | 9           | 27            | 33                |
| S7       | 10          | 10          | 10          | 30            | 36                |

---

## Structure du dossier `experiences/`

Chaque scénario possède son propre sous‑dossier (`S1/`, `S2/`, …) contenant :
experiences/
├── S1/
│ ├── classes/ # Emplois du temps par classe (CSV)
│ ├── teachers/ # Emplois du temps par enseignant (CSV)
│ ├── rooms/ # Occupation des salles (CSV)
│ ├── attributions.csv # Tableau enseignant → classe / matière / salle fixe
│ ├── summary.json # Métriques de résolution (temps, conflits, salles utilisées…)
│ ├── model_phase1.pb # Modèle CP‑SAT de la phase 1 (protobuf)
│ ├── model_phase2.pb # Modèle CP‑SAT de la phase 2
│ ├── model_phase3.pb # Modèle CP‑SAT de la phase 3
│ └── logs.txt # Journal de l'exécution
├── S2/
│ └── ...
└── ...

text

En cas d’échec d’un scénario, un fichier `error.log` est créé à la place des résultats.

---

## Utilisation de `batch_run.py`

Le script `batch_run.py` permet de relancer l'ensemble des expérimentations :

```bash
python batch_run.py