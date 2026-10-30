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

## Overleaf GitHub sync still linked
The GitHub repo was created by Overleaf's sync. Unlink it in Overleaf
(Menu > GitHub), otherwise a "pull from GitHub" copies the code into the paper.
