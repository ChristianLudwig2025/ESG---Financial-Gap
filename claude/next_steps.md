# Next steps

## Nachricht von Heiko an Christian (13.12.2026)

- Heiko hat die ESG-Datendatei (Masterdatei) bereinigt und einige Lücken gefüllt. Der
  aktuelle Stand liegt in der Hessenbox ("ESG - Financial Gap").
- Offen: Es fehlen noch Daten zu einigen Unternehmen. Die Formatierung muss noch
  vereinheitlicht werden. Beispiel: 110 % Zielerreichung steht teils als "110%", teils als
  1.1 und teils als "1,1" in der Datei.
- Heiko kann unter der Woche abends zwischendurch weiterarbeiten und sonst auf jeden Fall
  am nächsten Wochenende.

## Antwort Christian (15.12.2026)

- Heikos Stand vom 13.12. geprüft (`2_4`) und die eindeutig mechanischen Fehler mit
  `2_5_fix_mechanical.py` behoben. Neuer Stand: `ESG_Ziele_Panel_2023-2025_Stand_2026-12-15.xlsx`,
  Liste aller 7.700 geänderten Zellen in `Aenderungen_2026-12-13_zu_2026-12-15.xlsx`.
  **Ab jetzt nur noch diesen Stand bearbeiten.**
- Die Formatfrage ist erledigt: Alle Zahlen sind jetzt echte Zahlen mit einheitlicher Anzeige.
  110 % steht überall als 1,1 (Anteil). Gespeichert war fast alles schon als 1.1; die "110%"
  kamen nur aus der Zellformatierung.
- Fehler 793 -> 229. Offen (Prüfliste `Pruefliste_2026-12-15_geprueft_2026-12-15.xlsx`):
  35 Firmenjahre noch zu erheben (davon 17 für 2024, abhängig von Entscheidung 0.1),
  88 Zeilen Nicht-Mitglieder (Entscheidung 0.1), 33 ESG/Domäne/Zieltyp passt nicht,
  23 Basis-/Zieljahr als 0/1 (v. a. Aixtron 2025), 15 Text statt Zahl, 14 Pflichtfelder leer
  (DWS, Telekom 2025), 10 ISIN fehlt, 6 Indikator passt nicht, 3 negative Erreichung,
  2 fehlende goal_id (Aixtron 2025: zwei Zeilen "Marktposition" 1,41 und "Operatives Ergebnis"
  1,04 mit coded_by SSRN und source_sheet FY2024, aber anderen Werten als 2024. Sehen aus wie
  2025-Ziele, die in kopierte 2024-Zeilen eingetragen wurden. Wer hat sie eingetragen? Dann
  coded_by, source_sheet FY2025_MDAX und goal_id setzen. Bis dahin zählt 2_1 sie als FY2024).
- FY2024 zwischen 30.10. und 13.12. (`9_3_diff_masters.py`, Datei
  `Rohdaten_final/Diff_FY2024_2026-10-30_zu_2026-12-13.xlsx`): 4 Zeilen MBB SE entfernt
  (Nicht-Mitglied), 34 Zellen in 24 Zeilen geändert: 16 goal_type vereinheitlicht
  (z. B. Inklusion/Integrität -> "Ethik / Werte / Kultur", Reputation -> "Governance"),
  Aixtron 2024 drei Erreichungswerte nachgetragen, KSB Integration ergänzt, Airbus Zielwert.
  Damit 1.029 Ziele (SSRN 1.033), 699 mit Erreichung (SSRN 698). **goal_id wurde dabei neu
  durchnummeriert**: goal_id bitte nie neu vergeben, neue Zeilen bekommen eine neue Nummer am Ende.
- Frage an Heiko: Bei 9 Firmenjahren stand am 30.10. "keine Ziele offengelegt" (u. a. Linde,
  Software AG, Sto, Verbio 2023; CompuGroup, Sto, Encavis 2025). In deinem Stand ist `goal`
  dort leer, damit zählen sie als "noch zu erheben". Bewusst gelöscht?
- Sartorius 2025: Erreichung 1219 (vermutlich 1,219), bitte im Bericht prüfen.
- Blatt "Firmenjahre" ist veraltet (wird nicht automatisch aktualisiert).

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
