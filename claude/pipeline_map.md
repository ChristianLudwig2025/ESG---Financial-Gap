# Pipeline map

One row per script. A new script's row is written (and agreed) before its code; the Check
is decided before the script runs and is asserted in the script.

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| (none yet) | | | | |

Planned first rows (FY2024 replication of `Replication_package/code/`):

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `2_build/2_1_load_fy2024.py` | load sheet `Ziele`, rename to codebook names, parse achievement, log revenue | `1_data/raw/fy2024/Analysis_goal_achievement.xlsx` | `1_data/processed/targets_fy2024.parquet` | 1,033 targets; 698 with achievement (SSRN Table 1) |
| `3_main/3_1_descriptives.py` | Table 1 | `targets_fy2024.parquet` | `7_output/descriptives.parquet` | ESG N=476, n=342, mean 115, achieved 80 |
| `3_main/3_2_main_results.py` | Tables 2-7 | `targets_fy2024.parquet` | `7_output/main_results.pkl` | Table 2 col (1) ESG = 1.279 (0.216) |
| `4_robustness/4_1_appendix.py` | Tables A1-A9 | `targets_fy2024.parquet` | `7_output/appendix_results.pkl` | A9 SEs 3.619 / 4.081 |
| `7_output/7_1_tables.py` | write `tab_*.tex` | the result files | `Latex-Dateien/tables/` | every coefficient equals the SSRN table |
| `7_output/7_2_sync_overleaf.py` | copy tables to the Overleaf clone | `Latex-Dateien/tables/` | `../overleaf_paper/tables/` | file list printed; no-op if the clone is absent |
