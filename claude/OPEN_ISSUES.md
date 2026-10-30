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

## Paper: Table A6 clustering level
Not stated in the SSRN version. Settle with the replication.

## Paper: Table A9 standard errors
Restored from Excel's misparse of German "(3,619)" as -3619: (3.619), (4.081), 9.708,
(6.200), (1.144). Confirm with the replication.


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
