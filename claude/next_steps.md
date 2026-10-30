# Next steps

## Where we stand (30.10.2026)

- SSRN version (FY2024 cross-section) rebuilt in LaTeX and pushed to Overleaf
  (`../overleaf_paper/`). Tables there are STATIC transcriptions of the SSRN tables.
- This repo set up after the Barrage Signal layout. FY2024 data copied to
  `Codes/1_data/raw/fy2024/` (md5 identical to `Replication_package/data/`).
- FY2023 and FY2025 data: Christian is entering them into Excel files in `Rohdaten/`.
  MDAX FY2025 is still missing.

## Next

1. **Python replication of FY2024**: port `Replication_package/code/01-05_*.R` to
   `Codes/2_build` + `3_main` + `4_robustness` + `7_output`. Done when every number of
   Tables 1-7 and A1-A9 matches the SSRN version (A9 standard errors included).
   Then the generated tables replace the static ones under the same names.
2. **Harmonise to the codebook**: rename FY2024 variables to `Codebook_EN.docx` names
   and settle the conflicts in `OPEN_ISSUES.md` before pooling years.
3. **Panel analyses** once `Rohdaten/` is filled: year-by-year baseline, ESG x year,
   firm FE and firm-year FE (within-firm gap), DAX+SDAX balanced sample, ratcheting,
   ESG-score validation.
4. Handover note for Heiko (`claude/HANDOVER_Heiko.md`) before Christian's leave.
