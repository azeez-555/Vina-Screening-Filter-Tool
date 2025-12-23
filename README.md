# AutoDock Vina High-Throughput Screening Filter

A Python tool to extract, deduplicate, and filter binding affinities from large-scale virtual screening outputs.

## Usage Instructions
1. **Extract Scores:** In your output folder containing `.pdbqt` files, run:
   `findstr /s "REMARK VINA RESULT" *.pdbqt > raw_scores.txt`
2. **Run Script:** Place `vina_filter.py` in the same folder and run:
   `python vina_filter.py`

## Features
- **Deduplication:** Keeps only the best binding pose for each compound.
- **Artifact Removal:** Automatically filters out unrealistic energy scores (e.g., > -15.0 kcal/mol) often caused by atom clashes.

- **Scientific Cut-off:** Focuses on high-affinity leads (default -6.0 to -15.0 kcal/mol).
