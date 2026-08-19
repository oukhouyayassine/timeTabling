# batch_run.py

"""
Script batch pour exécuter tous les scénarios (S1 à S7)
et sauvegarder les résultats dans ./experiences/
"""

import os
import sys
import traceback
from datetime import datetime

# Importer les fonctions depuis le module solver
from timetable_solver import (
    solve_instance,
    save_experience,
    save_error_log
)

# Définition des scénarios : (identifiant, 1AC, 2AC, 3AC, salles disponibles)
SCENARIOS = [
    
    ("S1", 1, 1, 1, 5),
    ("S2", 2, 1, 1, 5),
    ("S3", 2, 1, 2, 5),
    ("S4", 3, 2, 1, 6),
    ("S5", 2, 2, 2, 6),
    ("S6", 3, 3, 2, 7),
    ("S7", 3, 3, 3, 7),
    ("S8", 4, 4, 4, 12),
    ("S9", 5, 5, 5, 19),
    ("S10", 6, 6, 6, 26),
    ("S11", 7, 7, 7, 30),
    ("S12", 8, 8, 8, 35),
    ("S13", 9, 9, 9, 60),
    ("S14", 10, 10, 10, 55),

]

# Dossier racine pour les expériences
BASE_FOLDER = "experiences"


def main():
    print("=" * 80)
    print("DÉMARRAGE DES EXPÉRIENCES")
    print(f"Date/heure : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Nombre de scénarios : {len(SCENARIOS)}")
    print("=" * 80)

    # Créer le dossier racine s'il n'existe pas
    os.makedirs(BASE_FOLDER, exist_ok=True)

    # Résumé final
    summary_results = []

    for scenario_id, n1, n2, n3, rooms in SCENARIOS:
        print("\n" + "-" * 80)
        print(f"TRAITEMENT DU SCÉNARIO {scenario_id}")
        print(f"Paramètres : 1AC={n1}, 2AC={n2}, 3AC={n3}, Salles={rooms}")
        print("-" * 80)

        try:
            # Résoudre l'instance
            results = solve_instance(
                num_1ac=n1,
                num_2ac=n2,
                num_3ac=n3,
                num_rooms=rooms,
                verbose=False  # Mettre True pour plus de détails pendant la résolution
            )

            # Sauvegarder les résultats
            save_experience(
                scenario_id=scenario_id,
                results=results,
                base_folder=BASE_FOLDER,
                verbose=True
            )

            summary_results.append({
                "scenario": scenario_id,
                "status": "SUCCESS",
                "phase3_time": results.get('phase3_time', 0),
                "extra_room_used": results.get('extra_room_used', False),
                "rooms_used": results.get('rooms_used', None),
                "actual_teachers_used": results.get('actual_teachers_used', None),
            })
            print(f"✅ Scénario {scenario_id} terminé avec succès.")

        except Exception as e:
            # En cas d'échec, sauvegarder un error.log
            error_traceback = traceback.format_exc()
            save_error_log(
                scenario_id=scenario_id,
                error_message=str(e),
                traceback_text=error_traceback,
                base_folder=BASE_FOLDER
            )
            summary_results.append({
                "scenario": scenario_id,
                "status": "FAILED",
                "error": str(e),
            })
            print(f"❌ Scénario {scenario_id} échoué : {e}")

    # Afficher le résumé final
    print("\n" + "=" * 80)
    print("RÉSUMÉ FINAL")
    print("=" * 80)
    for res in summary_results:
        if res["status"] == "SUCCESS":
            print(f"{res['scenario']:<5} : SUCCESS | temps phase3={res['phase3_time']:.1f}s | "
                  f"salles utilisées={res['rooms_used']} | enseignants={res['actual_teachers_used']}")
        else:
            print(f"{res['scenario']:<5} : FAILED  | erreur={res['error']}")
    print("\nTerminé.")


if __name__ == "__main__":
    main()