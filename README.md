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

| Scénario | Classes 1AC | Classes 2AC | Classes 3AC | Salles disponibles| Total classes  |
|----------|-------------|-------------|-------------|-------------------|-------------------|
| S1       | 1           | 1           | 1           | 5                 | 3                 |
| S2       | 2           | 1           | 1           | 5                 | 4                 |
| S3       | 2           | 1           | 2           | 5                 | 5                 |
| S4       | 3           | 1           | 2           | 6                 | 6                 |
| S5       | 2           | 2           | 2           | 6                 | 6                 |
| S6       | 3           | 3           | 2           | 7                 | 8                 |
| S7       | 3           | 3           | 3           | 9                 | 9                 |

---

## Structure du dossier `experiences/`

Chaque scénario possède son propre sous-dossier (`S1/`, `S2/`, …) contenant les résultats de l'expérience :

```text
experiences/
├── S1/
│   ├── classes/              # Emplois du temps par classe (CSV)
│   ├── teachers/             # Emplois du temps par enseignant (CSV)
│   ├── rooms/                # Occupation des salles (CSV)
│   ├── attributions.csv      # Enseignant → classe / matière / salle fixe
│   ├── summary.json          # Métriques de résolution
│   ├── model_phase1.pb      # Modèle CP-SAT de la phase 1
│   ├── model_phase2.pb      # Modèle CP-SAT de la phase 2
│   ├── model_phase3.pb      # Modèle CP-SAT de la phase 3
│   └── logs.txt              # Journal de l'exécution
│
├── S2/
│   └── ...
│
└── ...


En cas d’échec d’un scénario, un fichier error.log est créé à la place des résultats. 

...
---

## Utilisation de `batch_run.py`

Le script `batch_run.py` permet de relancer l'ensemble des expérimentations :

```bash
python batch_run.py