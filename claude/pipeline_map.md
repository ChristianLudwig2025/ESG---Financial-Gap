# Pipeline map

One row per script. A new script's row is written (and agreed) before its code; the Check
is decided before the script runs and is asserted in the script.

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `2_build/2_0_download_index_members.py` | Eikon: DAX/MDAX/SDAX members at the start of 2023, 2024, 2025, with ISIN; run by hand at a machine with Eikon running, not part of `run_all.py` | Eikon API (`EIKON_API_KEY` in repo `.env`) | `1_data/raw/index_members/index_members_eikon.csv` | exactly 40 / 50 / 70 members per index and year; every member has an ISIN; a firm is in one index per year |

| `2_build/2_1_load_targets.py` | load FY2023 (Bennet), FY2024 (SSRN), FY2025 SDAX (Bennet), FY2025 DAX (Simon); codebook names; clean values; drop empty rows; keep firm-only rows as "no targets disclosed"; match firms to the Eikon member list (ISIN, authoritative index); write the correction list for the coders | the four sheets in `1_data/raw/`, `index_members_eikon.csv`, `0_setup/firm_crosswalk.csv` | `1_data/processed/targets_panel.parquet`, `7_output/checks/korrekturliste.xlsx` | FY2024 = 1,033 targets / 698 with achievement; every coded firm matched to a member or listed as non-member; members per index-year present or listed as missing |
| `2_build/2_2_build_master_file.py` | one Excel with all target rows 2023-2025 in codebook order, ISIN and start-of-year index, a review column with every open problem, placeholder rows for members still to be coded (incl. MDAX 2025), a firm-year status sheet and a legend | `targets_panel.parquet`, `7_output/checks/korrekturliste.xlsx`, `index_members_eikon.csv` | `ESG-Financial Gap/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_<date>.xlsx` | target rows = 2,739 (as in the panel); every member of every covered index-year has a status; 50 MDAX 2025 placeholder rows |
| `2_build/2_3_download_controls.py` | Eikon, by ISIN: revenue, total debt, total assets (EUR, FY2021-2025), TRBC economic sector, ESG scores and CO2 scope 1/2; lagged controls per firm-year (target year t gets FY t-1; leverage = debt / assets x 100); run by hand at a machine with Eikon running, not part of `run_all.py` | `targets_panel.parquet`, `index_members_eikon.csv`, FY2024 file (known answer), Eikon API | `1_data/raw/controls/controls_eikon_fy.csv`, `controls_eikon_static.csv`, `controls_firm_year.csv` | unique ISIN x FY; SSRN FY2024 controls reproduced for at least 80 % of firms (revenue within 1 %, leverage within 0.5 pp, sector equal); firm-years without controls listed |
| `2_build/2_4_validate_master.py` | checks every row of the master Excel against the codebook and the Eikon member lists (32 rules: structure, sample/index, required fields, allowed values, numbers, consistency incl. indicator vs. pct, weights per plan, strict quantitative rule, cross-year coding); severity Fehler / Pruefen / Entscheidung; does NOT change the master; `--strict` exits 1 if Fehler remain (data-freeze criterion) | master Excel, `index_members_eikon.csv` | `Rohdaten_final/Pruefliste_<Stand>_geprueft_<date>.xlsx` (Funde, Je Zeile, Uebersicht, Regeln), `7_output/checks/2_4_validate_log.txt` | self-test on every run: one planted defect per rule (14 rules) must be found, else stop |
| `2_build/2_5_fix_mechanical.py` | fixes only errors with exactly one correct answer (M1 label case, M2 numbers stored as text, M3 "n.a" -> "n.a.", M4 percent text -> share, M5 weights in percent where the plan sums to 100, M6 `index` from the Eikon list, M7 helper sheets removed, M8 one display format for numbers, M9 `source_sheet` FY2025_MDAX, M10 space-only cells -> empty); dry run by default, `--apply` writes; run by hand, not part of `run_all.py` | latest master Excel, `index_members_eikon.csv` | new master `..._Stand_<today>.xlsx` (source unchanged), `Rohdaten_final/Aenderungen_<Stand>_zu_<today>.xlsx` (one row per changed cell) | after writing: same row and column count; every cell that differs from the source is in the change list, and no other |

| `3_main/3_1_ssrn_replication_fy2024.py` | Python port of the SSRN R pipeline (`Replication_package/code/01-05`): Tables 1-7 and A1-A9 on the FY2024 file, same samples, references, controls. Three variants: `ssrn` (reproduces R's cluster assignment by row position, a bug), `corrected` (each target clustered by its own firm), `eikon` (corrected clusters + Eikon controls from `2_3`) | `1_data/raw/fy2024/Analysis_goal_achievement.xlsx`, `controls_firm_year.csv`, `targets_panel.parquet`; the STATIC tables in `Latex-Dateien/tables/` for the comparison | `7_output/tables/ssrn_fy2024/{ssrn,corrected,eikon}/*.tex`, `coefficients_by_variant.csv`, `replication_report.txt` | variant `ssrn` equals every number of every SSRN table, apart from the documented differences in the script (4 star errors in the SSRN version, A1 R2, A8 not reproducible, SEs within 1.5 %); coefficients identical in both variants |

Helpers: `0_setup/estimation.py` (fits with CR1 firm-clustered SEs, emmeans-style predictions),
`0_setup/latex_tables.py` (SSRN table layout, number-by-number comparison),
`0_setup/table_texts.py` (captions, labels and notes of the 16 tables).

Still planned:

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `7_output/7_2_sync_overleaf.py` | copy generated tables to the Overleaf clone | `Latex-Dateien/tables/` | `../overleaf_paper/tables/` | file list printed; no-op if the clone is absent |

Checks and exploratory scripts (not in `run_all.py`):

| Script | Does | Reads | Writes | Check |
|---|---|---|---|---|
| `9_checks/9_1_quick_gap_by_year.py` | PRELIMINARY ESG-financial gap per year (descriptives; LPM/OLS with index FE and firm FE, firm-clustered SE) | `targets_panel.parquet` | `7_output/checks/9_1_quick_gap_by_year.txt` | FY2024 = SSRN Table 1 Panel A (ESG 342/115/80, financial 356/99/52) |
| `9_checks/9_2_quick_design_by_year.py` | PRELIMINARY design analyses of SSRN Tables 3-7 per year and pooled (LPM/OLS, index FE or firm x year FE) | `targets_panel.parquet` | `7_output/checks/9_2_quick_design_by_year.txt` | FY2024 = SSRN Table 1 Panel C (quant. ESG 232/116/78, qual. 110/112/83) |
