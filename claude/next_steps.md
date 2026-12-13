# Next steps

## Nachricht von Heiko an Christian (13.12.2026)

- Heiko hat die ESG-Datendatei (Masterdatei) bereinigt und einige Lücken gefüllt. Der
  aktuelle Stand liegt in der Hessenbox ("ESG - Financial Gap").
- Offen: Es fehlen noch Daten zu einigen Unternehmen. Die Formatierung muss noch
  vereinheitlicht werden. Beispiel: 110 % Zielerreichung steht teils als "110%", teils als
  1.1 und teils als "1,1" in der Datei.
- Heiko kann unter der Woche abends zwischendurch weiterarbeiten und sonst auf jeden Fall
  am nächsten Wochenende.

## Where we stand (30.10.2026)

- Paper: LaTeX rebuild of SSRN 6469820 in Overleaf (`../overleaf_paper/`), tables still STATIC.
- Data: Eikon member lists 2023-2025 (`2_0`), loader with checks (`2_1`), one master Excel
  `Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_2026-10-30.xlsx` (`2_2`). From now on the
  coders correct and extend only that file (column `review`).
- Preliminary results (`9_1`, `9_2`): the ESG-financial gap holds in 2023, 2024 and 2025, also
  within firm and among quantitative targets only. Details in `HANDOVER_Heiko.md`.
- Open decisions: FY2024 sample date, codebook rules (see `OPEN_ISSUES.md`).

## Next

1. Decisions with Christina and Heiko: FY2024 sample, codebook rules, journal, data sharing.
2. Switch `2_1` to read the master Excel (once the coders work in it).
3. Done 09.12.2026: Eikon controls per firm-year (`2_build/2_3`). The SSRN controls have
   errors (two swaps, 15 firms not lagged; `OPEN_ISSUES.md`). Next: decide whether FY2024
   uses the Eikon controls too, then merge the controls in the panel analyses.
   Checked: FY2024 with Eikon controls gives the same findings (`3_1`, variant `eikon`).
4. Done 09.12.2026: Python replication of FY2024 (`3_main/3_1`). Found a cluster bug in the
   SSRN SEs (see `OPEN_ISSUES.md`). Next: decide on corrected SEs, then generated tables to
   Overleaf (variant `corrected`).
5. Data check first (`PROJECT_PLAN.md` phase 1), then panel analyses (phase 2).

Plan for the paper (09.12.2026): `PROJECT_PLAN.md`: phase 0 decisions, phase 1 data check
(validation script 2_4, review column, index membership, missing firm-years, new variables,
double-coding, data freeze), phase 2 analyses, phase 3 paper.
Full to-do list: `HANDOVER_Heiko.md`.
