# Pipeline map

One row per script. A new script's row is written (and agreed) before its code; the Check
is decided before the script runs and is asserted in the script.

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `2_build/2_0_download_index_members.py` | Eikon: DAX/MDAX/SDAX members at the start of 2023, 2024, 2025, with ISIN; run by hand at a machine with Eikon running, not part of `run_all.py` | Eikon API (`EIKON_API_KEY` in repo `.env`) | `1_data/raw/index_members/index_members_eikon.csv` | exactly 40 / 50 / 70 members per index and year; every member has an ISIN; a firm is in one index per year |

| `2_build/2_1_load_targets.py` | load FY2023 (Bennet), FY2024 (SSRN), FY2025 SDAX (Bennet), FY2025 DAX (Simon); codebook names; clean values; drop empty rows; keep firm-only rows as "no targets disclosed"; match firms to the Eikon member list (ISIN, authoritative index); write the correction list for the coders | the four sheets in `1_data/raw/`, `index_members_eikon.csv`, `0_setup/firm_crosswalk.csv` | `1_data/processed/targets_panel.parquet`, `7_output/checks/korrekturliste.xlsx` | FY2024 = 1,033 targets / 698 with achievement; every coded firm matched to a member or listed as non-member; members per index-year present or listed as missing |
| `2_build/2_2_build_master_file.py` | one Excel with all target rows 2023-2025 in codebook order, ISIN and start-of-year index, a review column with every open problem, placeholder rows for members still to be coded (incl. MDAX 2025), a firm-year status sheet and a legend | `targets_panel.parquet`, `7_output/checks/korrekturliste.xlsx`, `index_members_eikon.csv` | `ESG-Financial Gap/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<date>.xlsx` | target rows = 2,739 (as in the panel); every member of every covered index-year has a status; 50 MDAX 2025 placeholder rows |

Planned first rows (FY2024 replication of `Replication_package/code/`):

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `2_build/2_1_load_fy2024.py` | load sheet `Ziele`, rename to codebook names, parse achievement, log revenue | `1_data/raw/fy2024/Analysis_goal_achievement.xlsx` | `1_data/processed/targets_fy2024.parquet` | 1,033 targets; 698 with achievement (SSRN Table 1) |
| `3_main/3_1_descriptives.py` | Table 1 | `targets_fy2024.parquet` | `7_output/descriptives.parquet` | ESG N=476, n=342, mean 115, achieved 80 |
| `3_main/3_2_main_results.py` | Tables 2-7 | `targets_fy2024.parquet` | `7_output/main_results.pkl` | Table 2 col (1) ESG = 1.279 (0.216) |
| `4_robustness/4_1_appendix.py` | Tables A1-A9 | `targets_fy2024.parquet` | `7_output/appendix_results.pkl` | A9 SEs 3.619 / 4.081 |
| `7_output/7_1_tables.py` | write `tab_*.tex` | the result files | `Latex-Dateien/tables/` | every coefficient equals the SSRN table |
| `7_output/7_2_sync_overleaf.py` | copy tables to the Overleaf clone | `Latex-Dateien/tables/` | `../overleaf_paper/tables/` | file list printed; no-op if the clone is absent |

Checks and exploratory scripts (not in `run_all.py`):

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `9_checks/9_1_quick_gap_by_year.py` | PRELIMINARY ESG-financial gap per year (descriptives; LPM/OLS with index FE and firm FE, firm-clustered SE) | `targets_panel.parquet` | `7_output/checks/9_1_quick_gap_by_year.txt` | FY2024 = SSRN Table 1 Panel A (ESG 342/115/80, financial 356/99/52) |
| `9_checks/9_2_quick_design_by_year.py` | PRELIMINARY design analyses of SSRN Tables 3-7 per year and pooled (LPM/OLS, index FE or firm x year FE) | `targets_panel.parquet` | `7_output/checks/9_2_quick_design_by_year.txt` | FY2024 = SSRN Table 1 Panel C (quant. ESG 232/116/78, qual. 110/112/83) |
