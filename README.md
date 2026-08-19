# Moroccan Middle School Timetable Generator

This repository presents the **experimental results** of an automatic timetable generator based on constraint programming using **OR-Tools CP-SAT**.

> ⚠️ **Note:** The solver code (`timetable_solver.py`) and the Streamlit application (`app.py`) are **not included** in this public repository. Only the batch execution script and the generated experimental results are shared.

---

## Repository Contents

| Item           | Description                                                                                                                                   |
| -------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `batch_run.py` | Python script that runs scenarios S1 to S7 and saves the results in `experiences/`.                                                           |
| `experiences/` | Directory containing, for each scenario, class, teacher, and room timetables in CSV format, along with performance metrics and CP-SAT models. |

---

## Experimental Scenarios

| Scenario | 1AC Classes | 2AC Classes | 3AC Classes | Available Rooms | Total Classes |
|----------|-------------|-------------|-------------|-----------------|---------------|
| S1       | 1           | 1           | 1           | 5               | 3             |
| S2       | 2           | 1           | 1           | 5               | 4             |
| S3       | 2           | 1           | 2           | 5               | 5             |
| S4       | 3           | 2           | 1           | 6               | 6             |
| S5       | 2           | 2           | 2           | 6               | 6             |
| S6       | 3           | 3           | 2           | 7               | 8             |
| S7       | 3           | 3           | 3           | 7               | 9             |
| S8       | 4           | 4           | 4           | 12              | 12            |
| S9       | 5           | 5           | 5           | 19              | 15            |
| S10      | 6           | 6           | 6           | 26              | 18            |
| S11      | 7           | 7           | 7           | 30              | 21            |
| S12      | 8           | 8           | 8           | 35              | 24            |
| S13      | 9           | 9           | 9           | 60              | 27            |
| S14      | 10          | 10          | 10          | 55              | 30            |
---

## `experiences/` Directory Structure

Each scenario has its own subdirectory (`S1/`, `S2/`, …) containing the corresponding experimental results:

```text
experiences/
├── S1/
│   ├── classes/              # Class timetables (CSV)
│   ├── teachers/             # Teacher timetables (CSV)
│   ├── rooms/                # Room occupancy schedules (CSV)
│   ├── attributions.csv      # Teacher → class / subject / fixed room assignments
│   ├── summary.json          # Solver performance metrics
│   └── logs.txt              # Execution log   
│   
│
│   
│
├── S2/
│   └── ...
│
└── ...
```

If a scenario fails, an `error.log` file is created in the corresponding scenario directory instead of the expected result files.

---

## Running `batch_run.py`

The `batch_run.py` script allows you to run all experimental scenarios:

```bash
python batch_run.py
```

The script automatically executes scenarios **S1 through S7** and stores the generated results in the `experiences/` directory.
