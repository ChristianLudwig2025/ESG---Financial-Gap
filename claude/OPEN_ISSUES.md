# Open issues

## Codebook vs FY2024 coding: integration
Codebook: `integration` in {additive, multiplier, modifier}, blank for financial targets.
FY2024 data and paper (Table 1 Panel G, Table 7): Additive / Factor-based / Other, with
financial targets classified too. Decide the panel definition before pooling.

## Codebook vs FY2024 coding: is_quantitative
Codebook rule: quantitative only if (a) numerical benchmark disclosed ex ante AND
(b) achievement reported against it. Was FY2024 coded with this rule? If not, recode
FY2024 or the panel mixes two definitions.

## Inter-rater reliability
Codebook plans 15% double-coding with Cohen's Kappa / Krippendorff's Alpha. Not in the
paper yet; referees will ask.

## MDAX FY2025 missing
Flag every preliminary panel result; also run each analysis on DAX+SDAX only.

## Paper: missing and doubtful references
Michaely et al. (2024) cited in Section 2, absent from every reference list. Six entries
marked `% VERIFY` in `Latex-Dateien/library.bib`.

## DECISION NEEDED: SSRN standard errors use wrong clusters (found 09.12.2026)
The R helper `vcovCL_firm_HC1` (`Replication_package/code/02_helpers.R`) took the row names
of `model.frame()` as positions into the data it was given. After `dplyr::filter()` the row
names restart at 1, so in every model estimated on a filtered subset (all main models: only
targets with reported achievement) target i got the firm of row i of the UNFILTERED data.
Proof: `3_main/3_1_ssrn_replication_fy2024.py` reproduces every SSRN SE only with this
misassignment (variant `ssrn`). Correct firm clustering (variant `corrected`):
coefficients, N and R2 unchanged; SEs change by factor 0.85-1.36; significance changes for
10 of 90 reported coefficients (list in `7_output/tables/ssrn_fy2024/replication_report.txt`).
No ESG main-effect coefficient loses significance (achievement indicator: 1 % in Tables 2,
6, 7, A8 in both variants; Table 2 col 2 gains: *** instead of **). Losses: ESG x MDAX/SDAX in the
intensity model (Table 2 col 4) no longer significant, MDAX in Table 2 col 1 no longer
significant. Further gain: Input in A4 (*).
Proposal: use the corrected SEs in every future version; tell readers in the next version.
Tables A8, A9 and the Poisson A7 were not affected (clusters aligned there).

## Paper: errors in the SSRN tables found by the replication (09.12.2026)
- Stars contradicting the printed coefficient/SE: Table 3 (-0.953, prints **, is ***),
  Table 7 (0.145, prints *, is **), Table A6 (-0.747, prints *, is **; 2.285, prints **, is ***).
- Table A1: the four R2 values do not belong to the reported models (correct: 0.036, 0.079,
  0.070, 0.092); coefficients and N are right.
- Table A8: N = 689 in the SSRN version, 698 on the data file; coefficients differ. Not
  reproducible, probably computed on an earlier data version.
- Table A9: the restored SEs (3.619, 4.081, 9.708, 6.200, 1.144) are confirmed (Python
  3.623, 4.085, 6.206, 1.145: within the SE tolerance).
- Table A6 clustering: firm level, as everywhere (same cluster misassignment as above).
- SEs in general: R's sandwich gives SEs up to ~1.3 % smaller than the CR1 formula in Python
  (third decimal only, never changes stars). Cause not identified.


## DECISION NEEDED: errors in the SSRN control variables (found 09.12.2026)
`2_build/2_3_download_controls.py` downloads the controls from Eikon and compares them with
`revenue_2023`, `leverage_2023`, `branche` of the FY2024 file (152 firms). Revenue matches
for 130 (within 1 %), leverage for 127 (within 0.5 pp), sector for 149. The SSRN revenue
field is "Revenue from Business Activities - Total" (exact for banks and insurers too),
leverage = total debt / total assets x 100, sector = TRBC economic sector. The mismatches:
- **Two row swaps:** DHL and Deutsche Telekom carry each other's revenue, leverage and
  sector (DHL "Technology", Telekom "Industrials"); Fresenius SE and Fresenius Medical Care
  carry each other's revenue and leverage.
- **Not lagged for 15 firms with a non-calendar fiscal year** (Siemens, Siemens Energy,
  Siemens Healthineers, Infineon, ThyssenKrupp, TK Nucera, TUI, Stabilus, Carl Zeiss Meditec,
  Schott Pharma, KWS, Suedzucker, Hornbach, Heidelberger Druck, BVB): the SSRN file has the
  fiscal year ending in 2024, the paper says controls are lagged by one year.
- 12 firms: revenue right, leverage differs (Eikon restated total debt; largest:
  Flatexdegiro 2.5 vs 81.9, Deutsche Boerse 3.7 vs 10.0, Carl Zeiss Meditec, Stabilus).
- Qiagen, W&W: revenue differs (restatement). Deutsche Beteiligungs AG: no SSRN revenue
  (so it drops from every regression with controls).
Proposal: use the Eikon controls of `controls_firm_year.csv` for all years, including
FY2024, so the panel has one definition.
**Checked 09.12.2026** (`3_1`, variant `eikon` = corrected clusters + Eikon controls, vs
`corrected`): N 698 -> 696 (Friedrich Vorwerk and MBB have no ISIN match, they were no index
members at the start of 2024). Coefficients move little (median |change| 0.015, max 0.18).
Every ESG main effect keeps its significance level (e.g. Table 2: 1.259***, 0.902***,
0.137***). Stars change for 7 of 90 coefficients, none of them an ESG main effect: Table 2
col 3 MDAX * -> **, SDAX ** -> ***; Table 4 Input (A: * -> **, B: n.s. -> *); A4 Output
** -> *; A1 B SDAX *** -> **; Table 6 LTI * -> n.s. The 7 sign changes are all coefficients
near zero, n.s. in both. So the findings do not depend on the control errors. Leverage of banks and insurers
(debt / assets) is not comparable to industrial firms; consider a financials dummy or
dropping leverage for them.

## Raw data received 30.10.2026: findings of the first check
Files: `Rohdaten/SDAX_2025 (1).xlsx` (Bennet: SDAX 2025, DAX/MDAX/SDAX 2023) and
`Rohdaten/Analysis_goal_achievement.xlsx` (Simon: DAX 2025; its Ziele2024 = SSRN data, identical).
- Bennet's `Ziele2024` is NOT the SSRN data: 7 rows of Deutsche Pfandbriefbank and Pfeiffer
  Vacuum FY2023 targets sit in place of Traton and Hornbach rows (goal_id 658-661, 829-831),
  Flatexdegiro STI->LTI in 2 rows. Use the SSRN sheet for FY2024.
- Target rows: FY2023 948 (153 firms; DAX 316, MDAX 300, SDAX 332), SDAX 2025 421 (68 firms),
  DAX 2025 336 (41 firms, 8 of them coded index=2). MDAX 2025 missing.
- Empty or placeholder rows: FY2023 58 (firm name only, e.g. "DWS STI?"), SDAX 2025 4,
  DAX 2025 481 empty rows with achievement_binary = 0 prefilled (565 zeros for 336 targets).
- Values to check: negative achievement (ABOUT YOU EBITDA -1.32 in SDAX 2025; Zalando
  "Nachhaltige Lieferkette" -0.1 in DAX 2025); text values "97,12%%", ">100%", "Review".
- Coding variants: "Qunatitativ", "Outcome "/"Output " (trailing space), "additiv",
  "Multiplikativ", combined domains "E,S,G"/"E,G,S", "Keine" as integration, firm names with
  leading space (" BASF SE"). DAX 2025 uses old column names (company, achievement_binary).

## DECISION NEEDED: the SSRN FY2024 sample is not "members at the start of 2024"
Checked 30.10.2026 against the Eikon member lists (2_0). Coded firms vs members at the start of
2023 / 2024 / 2025 (same index): FY2023 146 / 137 / 126 of 157; FY2024 (SSRN) 109 / 126 / 138
of 152; SDAX 2025 46 / 57 / 67 of 70. So FY2023 and FY2025 follow the start-of-year rule, but
the SSRN FY2024 sample matches the composition at the START OF 2025 (collected then). At the
start of 2024, 11 coded firms were no members (e.g. Douglas, Renk, TUI, Springer Nature,
Alzchem) and 17 members are absent (e.g. Covestro, Vitesco, MorphoSys, Telefonica Dtl., Synlab);
17 firms carry a different index. The SSRN regressions use the coded index.
Options: (a) recode FY2024 to the start-of-2024 rule (code the 17 missing firms, move the 11
non-members out, re-assign the index) and report the SSRN numbers as replicated with the old
sample; (b) keep FY2024 as is and state the different sample date. (a) is consistent with
the codebook and the other years.
