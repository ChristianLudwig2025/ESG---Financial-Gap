# Projektplan: ESG-Financial Gap (Panel 2023-2025)

Stand: 30.10.2026. Paper: "How Challenging Are ESG Targets in Executive Compensation?
The ESG-Financial Performance Gap" (Bannier, Ludwig, Mussmann; SSRN 6469820).

## Ziel

Die SSRN-Fassung (Querschnitt FY2024) zu einem Panel FY2023-FY2025 ausbauen und für ein gutes
C-Journal einreichen. Die Kernfrage bleibt: Sind ESG-Ziele in der Vorstandsvergütung leichter
zu erreichen als finanzielle Ziele? Das Panel soll zeigen, dass 2024 kein Ausreißerjahr war, und
den Befund durch Vergleiche innerhalb derselben Firma absichern.

Zielzeitschrift: noch offen (Entscheidung mit Christina und Heiko).

## Phasen

### Phase 1: Datenbasis (laufend)

| # | Aufgabe | Wer | Fertig, wenn |
|---|---|---|---|
| 1.1 | Indexmitglieder zu Jahresbeginn 2023-2025 (Eikon, mit ISIN) | erledigt (Skript `2_0`) | 40/50/70 je Jahr, alle mit ISIN |
| 1.2 | Einlesen, Bereinigen, Abgleich mit Mitgliedern | erledigt (Skript `2_1`) | FY2024 = 1.033 Ziele / 698 mit Erreichung |
| 1.3 | Eine gemeinsame Rohdatendatei | erledigt (Skript `2_2`) | `Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_2026-10-30.xlsx` |
| 1.4 | Entscheidung Stichprobe 2024 (Stichtag Anfang 2024 statt Anfang 2025) | Christian, Christina, Heiko | Entscheidung in `OPEN_ISSUES.md` festgehalten |
| 1.5 | Korrekturen der Hiwis in der gemeinsamen Datei (Spalte `review`) | Bennet, Simon | Spalte `review` leer |
| 1.6 | Fehlende Firmenjahre erheben: MDAX 2025 (46), weitere 28 Platzhalter | Hiwis | keine Zeile "NOCH ZU ERHEBEN" |
| 1.7 | Codebook-Fragen klären: Integration, `is_quantitative`-Regel, kombinierte Domänen | Christian, Heiko | Regeln im Codebook, Daten entsprechend codiert |
| 1.8 | Inter-Rater-Reliabilität: 15 % doppelt codieren, Kappa/Alpha | Hiwis, Heiko | Kennzahlen für die Methodensektion |
| 1.9 | Kontrollvariablen 2022-2024 aus Eikon per ISIN (Umsatz, Verschuldung, Branche, ESG-Scores) | **erledigt 09.12.2026** (Skript `2_3`) | 492 von 494 Firmenjahren; Fehler der SSRN-Kontrollvariablen in `OPEN_ISSUES.md` |
| 1.10 | `2_1` auf die gemeinsame Datei umstellen | erledigt | Pipeline liest die Masterdatei |

### Phase 2: Replikation FY2024 in Python

| # | Aufgabe | Fertig, wenn |
|---|---|---|
| 2.1 | R-Pipeline (`Replication_package/code/`) nach Python portieren, Tabellen 1-7, A1-A9 | **erledigt 09.12.2026** (`3_main/3_1`): alle Zahlen reproduziert bis auf dokumentierte Fehler der SSRN-Fassung (`OPEN_ISSUES.md`) |
| 2.2 | Entscheidung: korrigierte Standardfehler (Cluster-Fehler im R-Code) | Christian, Christina, Heiko |
| 2.3 | Generierte Tabellen (Variante `corrected`) ersetzen die statischen in Overleaf | `output_spec.md`: alle Status GENERATED |
| 2.4 | Tabelle A9 (Standardfehler) und A6 (Clustering) bestätigen | erledigt 09.12.2026 |

### Phase 3: Panel-Analysen

| # | Analyse | Zweck |
|---|---|---|
| 3.1 | Basisregression je Jahr und gepoolt, ESG x Jahr | Stabilität des Befunds |
| 3.2 | Firmen-FE und Firma x Jahr-FE | Abstand innerhalb derselben Firma |
| 3.3 | Abstand nur unter quantitativen Zielen | ESG-Vorsprung nicht durch qualitative Ziele getrieben |
| 3.4 | Quantitativ vs. qualitativ innerhalb ESG über die Jahre | vorläufig: qualitativ häufiger "erreicht" (2023, 2025) |
| 3.5 | Tabellen 3-7 je Jahr (Kategorie, Unterbereich, STI/LTI, Integration) | Robustheit der Design-Befunde |
| 3.6 | Marktbasierte Ziele vs. Marktumfeld je Jahr und Index | Test der Erklärung "schwaches Börsenjahr 2024" |
| 3.7 | Ratcheting: werden ESG-Ziele nach Übererfüllung angehoben? (`target_value`, `has_baseline`) | neuer Beitrag |
| 3.8 | Abgleich mit ESG-Score-Veränderungen | "leicht" vs. echte ESG-Leistung |
| 3.9 | Robustheit: nur DAX+SDAX in allen Jahren (balanciert), Logit mit Kontrollen, Winsorisierung der Intensität | MDAX-2025-Lücke und Ausreißer |

### Phase 4: Paper

| # | Aufgabe |
|---|---|
| 4.1 | Daten- und Methodenteil auf das Panel umschreiben (Stichprobe, Stichtag, Codierung, Reliabilität) |
| 4.2 | Ergebnisse und Diskussion aktualisieren, neue Befunde (3.2, 3.3, 3.4, 3.7) einbauen |
| 4.3 | Literatur: Michaely et al. (2024) ergänzen, sechs `% VERIFY`-Einträge prüfen, Ratcheting-Literatur |
| 4.4 | Zeitschrift wählen, Format anpassen, anonyme Fassung (`\blindreviewtrue`) |
| 4.5 | Prüfung vor Einreichung |

## Arbeitsweise

- Paper: Overleaf-Projekt `6ae48b0c7788557907bcc2fd`. Code: GitHub `ChristianLudwig2025/ESG---Financial-Gap`.
- Zahlen im Paper kommen nur aus Skripten. Tabellen werden generiert, nie abgetippt.
- Vorläufige Ergebnisse tragen den Hinweis "vorläufig", bis 1.4 bis 1.7 erledigt sind.
