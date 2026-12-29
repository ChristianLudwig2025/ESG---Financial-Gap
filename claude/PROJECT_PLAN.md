# Projektplan: ESG-Financial Gap (Panel 2023-2025)

Stand: 18.12.2026 (Regelvorschlag Umweltquoten in 0.2). Paper: "How Challenging Are ESG Targets in Executive Compensation?
The ESG-Financial Performance Gap" (Bannier, Ludwig, Mussmann; SSRN 6469820).

## Ziel

Die SSRN-Fassung (Querschnitt FY2024) zu einem Panel FY2023-FY2025 ausbauen und einreichen.
Kernfrage: Sind ESG-Ziele in der Vorstandsvergütung leichter zu erreichen als finanzielle Ziele?
Das Panel zeigt, ob 2024 ein Ausreißerjahr war, und sichert den Befund durch Vergleiche innerhalb
derselben Firma ab. Für ein B-Journal braucht es zusätzlich eine Antwort auf die Frage "leicht
erreichbar oder einfach gut?" (Abschnitt 2.4).

Reihenfolge: **erst die Daten (Phase 1), dann die Analysen (Phase 2), dann das Paper (Phase 3).**
Keine Analyse für das Paper läuft, bevor der Datenstand eingefroren ist (1.9).

## Was schon erledigt ist

| Was | Wo |
|---|---|
| Indexmitglieder zu Jahresbeginn 2023-2025 mit ISIN (Eikon) | Skript `2_0` |
| Einlesen, Bereinigen, Abgleich mit Mitgliedern; eine gemeinsame Masterdatei | Skripte `2_1`, `2_2`; `Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_2026-10-30.xlsx` |
| Python-Replikation aller SSRN-Tabellen; Cluster-Fehler in den SSRN-Standardfehlern gefunden | Skript `3_1`, `OPEN_ISSUES.md` |
| Kontrollvariablen aus Eikon für alle Firmenjahre (Umsatz, Verschuldung, Sektor, ESG-Scores, CO2) | Skript `2_3` (492 von 494 Firmenjahren) |
| FY2024 mit Eikon-Kontrollvariablen neu gerechnet: Befunde unverändert | `3_1`, Variante `eikon`; `OPEN_ISSUES.md` |
| Vorläufige Panel-Ergebnisse: Abstand hält in allen Jahren, innerhalb der Firma, unter quantitativen Zielen | `9_1`, `9_2` |

## Phase 0: Entscheidungen vor der Datenarbeit

Diese Punkte legen fest, was die Hiwis prüfen und erheben. Sie müssen deshalb vor Phase 1
entschieden sein. Wer: Christian, Christina, Heiko.

| # | Entscheidung | Empfehlung |
|---|---|---|
| 0.1 | Stichtag der Stichprobe 2024 | **ENTSCHIEDEN 15.12.2026: Jahresbeginn** (Indexzusammensetzung zum 1.1. laut Eikon, in allen Jahren). Begründung: Ein späterer Stichtag wählt nach der Wertentwicklung im Zieljahr aus (Skript `9_4`: Aufsteiger erreichten 6 von 6 marktbasierten Zielen, übrige Firmen 34 %). SSRN-Zusammensetzung nur als Robustheit (2.6). Firmen, die im Jahr ausscheiden, bleiben drin, wenn es einen Vergütungsbericht gibt. **21.12.2026:** Die Zeilen von Nicht-Mitgliedern (88 Zeilen, 14 Firmenjahre, `2_4` I01) bleiben im Master und werden in der Analyse ausgeschlossen. So bleibt die SSRN-Zusammensetzung als Robustheit möglich |
| 0.2 | Codebook-Regeln: Integration, strenge `is_quantitative`-Regel auch für 2024, kombinierte Domänen ("E,S,G"), **Jahreszuordnung (`year`)** | **ENTSCHIEDEN 21.12.2026 (Christian):** (1) `is_quantitative` bleibt wie bisher codiert. Eine Kennzahl mit Zahl ist Quantitativ, auch wenn die Erreichung fehlt. Es gibt keine strenge Variante, Codebook 5.3 wird an diese Praxis angepasst. **Ergänzt 29.12.2026 (Christian):** Eine Kennzahl ohne offengelegten Zielwert ist qualitativ, es sei denn, Angaben im Bericht (z. B. eine Einheit) deuten darauf hin, dass es intern einen Zielwert gibt, der nur nicht veröffentlicht wurde, etwa bei Kennzahlen, die üblicherweise gemessen werden (z. B. "CO2-Emissionen senken"), dann quantitativ. Das ersetzt den Satz aus Codebook v1.0, nach dem intern gesetzte, nicht offengelegte Zielwerte qualitativ sind. (2) Abweichendes Geschäftsjahr: **UMENTSCHIEDEN 29.12.2026 (Christian): `year` = Kalenderjahr, in dem das Geschäftsjahr beginnt (GJ 2023/24 = 2023), wie in Codebook v1.0. Die Indexliste ist die vom Beginn dieses Kalenderjahres (GJ 2023/24: 2.1.2023), sie liegt damit immer vor dem Beginn des Geschäftsjahres.** Am 21.12.2026 war zunächst das Kalenderjahr des GJ-Endes entschieden worden (GJ 2024/25 = 2025). Folge: Firmenjahre, die im Master nach dem GJ-Ende eingetragen sind (am 21.12. z. B. METRO 2025 = GJ 2024/25), werden nach der Zusammenführung der Durchsicht um ein Jahr verschoben, Stichprobe und `index` dieser Firmen nach der Liste des neuen Jahres. (3) Die Umweltquoten-Regel (unten) ist angenommen. Die betroffenen Zeilen werden vor dem Umcodieren am Bericht geprüft. (4) Kostenziele: **ENTSCHIEDEN 29.12.2026 (Christian): Input.** Ziele, die eine Kosten- oder Ausgabengröße in absoluter Höhe begrenzen oder die Einhaltung eines Budgets verlangen, sind Input. Kennzahlen, die Kosten mit Erträgen oder Ergebnissen verrechnen, bleiben Outcome (Vorschlag und betroffene Zeilen unten bei "Kostenziele"). Die Zeilen werden nach der Zusammenführung der Durchsicht umcodiert. (5) LTI-Tranchen: In ein Firmenjahr gehört immer die im Jahr gewährte Tranche (Erreichung meist n.a.). Die im Jahr ausgelaufene Tranche kommt zusätzlich dazu, wenn ihre Erreichung berichtet wird, mit einer Zeile je Tranche (Codebook is_STI_or_LTI). Anlass: METRO 2023 ist mit der gewährten Tranche codiert, METRO 2024 mit der ausgelaufenen, so fehlen 2024 die ESG-Ziele CO2 und Lebensmittelabfälle. **Präzisiert am 28.12.2026 (Christian):** (a) Die im Jahr gewährte Tranche bleibt immer drin, auch ohne Erreichung (n.a.). Es wird nichts gelöscht. (b) Jede weitere Tranche, deren Laufzeit das Jahr enthält, kommt ebenfalls dazu, weil ihre Ziele in dem Jahr verfolgt wurden (wie bei der gewährten Tranche). Ist eine Erreichung für dieses Jahr berichtet, wird sie eingetragen, sonst n.a. Als Erreichung für das Jahr gelten Jahresscheiben laufender Tranchen und die Erreichung der im Jahr ausgelaufenen Tranche, auch wenn sie nur für den ganzen Zeitraum berichtet wird (z. B. Ströer 2023, Tranche 2021 bis 2023). Tranchen, die vor dem Jahr endeten oder erst danach beginnen, gehören nicht dazu. (Zuerst am 28.12. mit "laufende Tranchen ohne Erreichung kommen nicht dazu" eingetragen, am selben Tag von Christian korrigiert.) (c) Sind Kennzahl, Zielwert (falls berichtet) und Erreichung in zwei oder mehr Tranchen gleich, steht das Ziel nur einmal, die anderen Tranchen werden in `comments` genannt. Zwei n.a. gelten dabei als gleich, zwei laufende Tranchen mit derselben Kennzahl, ohne berichteten Zielwert und ohne Erreichung ergeben also eine Zeile. Weicht eines davon ab (z. B. gleiche Erreichung 150 %, aber anderer Zielwert), bleiben es getrennte Zeilen. Dasselbe Ziel in STI und LTI bleibt bei zwei Zeilen (Codebook 5.5, erster Satz). Codebook 5.5 (zweiter Satz, überlappende Tranchen) wird entsprechend geändert. (6) Zu- und Abschläge in Prozentpunkten: `achievement_pct` = 1 + Zuschlag/Maximum (z. B. +2,0 von höchstens ±2,5 Pp. ergibt 1,8, das Maximum ergibt 2,0, das Minimum 0). So hat Simon Mercedes 2025 codiert. Die Regel kommt ins Codebook. (7) **Gewichte (ENTSCHIEDEN 23.12.2026, Christian): `ESG_weight` wird nicht ausgewertet.** Grund: Der ESG-Anteil unterscheidet sich in vielen Firmen zwischen den Vorstandsmitgliedern (im Nachschlagen 62 von 574 Einträgen), der Master sammelt aber die Ziele des ganzen Vorstands. Ein einzelner Anteil passt dann nicht zu den Zeilen. Mit dem Wert des Vorsitzenden entstanden Widersprüche, z. B. GFT 2023: Die CEO hat kein Nachhaltigkeitsziel, die ESG-Zeilen stammen von den anderen Direktoren. Wird ein Gewicht je Ziel gebraucht, gilt nur die Zahl der Ziele: Jedes Ziel bekommt 1 / Zahl der Ziele der Firma im Jahr (alle Ziele des Firmenjahres, STI und LTI zusammen). Das wird in der Analyse aus den Zeilen berechnet, eine Spalte im Master ist nicht nötig. `weight_pct` wird ebenfalls nicht ausgewertet. Die am 22.12. geschriebenen 1.005 Zellen in `ESG_weight` (2023 und 2025) bleiben stehen, jede mit Beleg in `Review_Claude/esg_weight_2026-12-22/`, damit eine Gutachterfrage nach Gewichten beantwortet werden kann. Sie werden nicht vervollständigt, 2024 wird nicht angeglichen. `3_1` (Nachbau der SSRN-Fassung FY2024) bleibt unverändert. Paper: Der Abschnitt "ESG Target Weighting and Target Achievement" (`06_robustness.tex`, Tabelle `tab_a_esg_weight`) und die Sätze zu den Gewichten in Executive Summary, Diskussion und Schluss ("lower formal weights", "no robust relationship between approximated ESG weights") gehen für das Panel nicht mehr. Offener Punkt für die Überarbeitung (3.4). (8) **Zielerreichung bei mehreren Vorstandsmitgliedern (ENTSCHIEDEN 23.12.2026, Christian, bisherige Praxis):** Gilt ein Ziel für mehrere Vorstandsmitglieder mit unterschiedlicher Erreichung, wird in `achievement_pct` der einfache Mittelwert über die Mitglieder eingetragen, für die eine Erreichung genau dieses Ziels berichtet ist. Eine Gesamterreichung, die auch andere Ziele enthält, geht nicht ein. Gilt das Ziel nur für den CEO, steht seine Erreichung. Kommt ins Codebook (`achievement_pct`). Der Nachtlauf kannte die Regel nicht: Funde, die einen Mittelwert über Vorstände durch den Wert eines Mitglieds ersetzen, werden bei der Durchsicht abgelehnt. (9) **Einzelziele (ENTSCHIEDEN 29.12.2026, Christian):** Jedes Einzelziel eines Vorstandsmitglieds mit ESG- oder Finanzdefinition wird eine Zeile, auch wenn es nur für ein Mitglied gilt (laut Nachtlauf z. B. 1&1 2025, Konzern-Opex als persönliches Ziel eines Mitglieds, nicht am Bericht geprüft). Die betroffenen Mitglieder stehen in `comments`, die Erreichung bei mehreren Mitgliedern nach (8). (10) **Teilziele (ENTSCHIEDEN 29.12.2026, Christian):** Verschiedene Kennzahlen eines Bündels werden je eine Zeile (laut Nachtlauf z. B. BMW 2025: CO2 Scope 1/2, Scope 3 und ESG-Index in der Dimension "Ökologische Nachhaltigkeit"), mit der Erreichung je Teilziel oder sonst der des Bündels (Codebook 5.4). Dieselbe Kennzahl für mehrere Segmente oder Bereiche (z. B. Umsatz je Segment) wird eine Zeile (Christians bisherige Praxis). Ihre Erreichung ist das Mittel der Segment-Erreichungen, gewichtet mit den Segmentgewichten aus dem Bericht, ohne Gewichte das einfache Mittel. (11) **Modifikatoren (ENTSCHIEDEN 29.12.2026, Christian):** Benannte ESG- oder Finanzkriterien eines Modifikators oder Multiplikators werden je eine Zeile, `achievement_pct` ist der für das Jahr festgesetzte Faktor (laut Nachtlauf z. B. Atoss 2025: 1,04), auch wenn er für mehrere Kriterien zusammen gilt. Bei ESG-Kriterien ist `integration` modifier bzw. multiplier. Faktoren, die der Aufsichtsrat nach Ermessen ohne eigenes Ziel festsetzt (laut Nachtlauf z. B. Traton 2023, Governance-Faktor 0,9 bis 1,1, Regelwert 1,0), werden nicht aufgenommen. Folge für (9) bis (11): Die Funde des Nachtlaufs dazu (106, 57 und 44 fehlende Ziele laut Nachtlauf-Fundliste) werden nach der Zusammenführung der Durchsicht nach diesen Regeln geprüft und angenommene mit `2_9` eingetragen. Codebook: Abschnitt 1 (ein Satz), Abschnitt 3 (drei neue Absätze), 5.4 (ein Punkt). **Vorgeschichte zu (7), überholt am 23.12.2026:** Am 22.12.2026 entschieden: Wie im Paper wird nur der ESG-Anteil je Firma, Jahr und Komponente (STI bzw. LTI) ausgewertet. Er steht in `ESG_weight`, mit demselben Wert auf jeder Zeile der Komponente und 0 für eine Komponente ohne ESG-Ziele (Konvention 2024). Gewichte je Ziel (`weight_pct`) bleiben als Rohspalte stehen, werden aber weder geprüft noch ausgewertet. Grund: Gewichte je Ziel sind schwer zu erheben und 2023/2025 uneinheitlich (Summe je Komponente nur in 154 von 244 bzw. 199 von 275 Komponenten gleich 1). Umgesetzt am 22.12.: 189 saubere Komponenten (Summe 1, ESG additiv, kein Fund des Nachtlaufs, der die ESG-Summe ändern kann) mit `2_8` abgeleitet, 490 Zellen (`Korrekturen_2026-12-22_ESG_weight_2023_2025.csv`). 412 Komponenten in 271 Firmenjahren werden im Bericht nachgesehen (`Review_Claude/esg_weight_2026-12-22/ESG_weight_nachschlagen_2026-12-22.xlsx`), davon 407 per KI-Lauf mit Beleg (Seite, Zitat), 5 Komponenten von Nicht-Mitgliedern entfallen. Regel für ESG als Faktor (ENTSCHIEDEN 22.12.2026, Christian): Nennt der Bericht einen Anteil, wird er übernommen. Ist ESG ein reiner Faktor oder Zu-/Abschlag ohne genannten Anteil, bleibt `ESG_weight` leer und die Spanne kommt in die Notiz (Ausschluss aus Tabelle A9 als "insufficient information"). 2024 ist hier uneinheitlich (z. B. Mercedes STI 0,35, Nagarro STI 0,02) und wird nach derselben Regel angeglichen. Weitere Regeln des Laufs: Liegen ESG-Ziele in einem Teilblock, wird multipliziert (50 % kollektiv × 20 % ESG = 0,1). Stehen ESG-Ziele ohne Aufteilung in einem gemeinsamen Block mit anderen Zielen, ist der Anteil nicht bestimmbar (leer). Bei LTI gilt der Anteil je Tranche, eine ausgelaufene Tranche ohne ESG-Ziele bekommt 0. Vorschlag Claude, angewendet in 35 geschriebenen Einträgen, mit der Entscheidung vom 23.12. hinfällig: Unterscheidet sich der Anteil zwischen Vorstandsmitgliedern, gilt der Wert des Vorsitzenden (markiert). Für die Analyse: Hat ein Firmenjahr zwei LTI-Tranchen (Regel 5), wird je Tranche durch die Zahl ihrer ESG-Ziele geteilt. Vorher galt: eine Regel für alle Jahre; 2024 nachcodieren, wo nötig. **`year` = Leistungsjahr des Ziels (ENTSCHIEDEN 29.12.2026, Christian)** (das Jahr, dessen Leistung gemessen wird), nicht das Jahr des Berichts, in dem es steht. Grund: Manche Firmen berichten nach Zufluss und zeigen im Vergütungsbericht t die Bonusziele für t-1 (Beispiel BayWa, Bericht 2024, S. 9: Jahresbonus 2023; die Bonusziele 2024 stehen erst im Bericht 2025). Ziele und Erreichung eines Leistungsjahres können so aus zwei Berichten stammen; `source` nennt dann beide. Beim Erheben auf solche Hinweise im Bericht achten (das Prüfskript erkennt sie nicht). **Kostenziele: Input statt Outcome? ENTSCHIEDEN 29.12.2026 (Christian): Input, nach dem Vorschlag unten (siehe (4)).** Vorgeschichte: VERTAGT (15.12.2026): für den Datenstand bleibt die bisherige Regel, Kostenziele werden als Outcome codiert; neue Kostenziele bekommen in `comments` den Vermerk "Kandidat Input (Entscheidung 0.2)", damit sie später schnell umcodiert werden können. Frühestens nach dem Einfrieren wieder aufnehmen, z. B. als Robustheitsprüfung (Christian: eher Input). Bisher gilt "finanzielle Ziele = Outcome" ohne Ausnahme. Vorschlag: Ziele, die eine Kosten- oder Ausgabengröße in absoluter Höhe begrenzen oder die Einhaltung eines Budgets verlangen, sind Input (Codebook-Definition: "resources at disposal"). Kennzahlen, die Kosten mit Erträgen oder Ergebnissen verrechnen, bleiben Outcome (Cost-Income-Ratio, Aufwand-Ertrag-Relation, EBIT minus Kapitalkosten, EBITDA minus CAPEX). Betroffen nach Stichwortsuche am 15.12.2026 (Stand 2026-12-15): 12 Zeilen, nämlich W&W Kosteneffizienz Verwaltungsaufwand (2023-2025, Definition prüfen: Betrag oder Quote?), W&W Kostensenkung (2023, 2024), W&W Einhaltung IT-Budget (2023-2025, 2023 als Output, 2024/2025 als Outcome codiert, also schon jetzt uneinheitlich), MorphoSys Budget Betriebsausgaben 2023, Hella Fixkosten 2025, United Internet Fixkosten 2025, Flatexdegiro Personalkosten 2025; dazu neu BayWa Kosten der Zentralbereiche 2023. Folge: Input hat bisher 35 Ziele, alle ESG; mit der Regel kämen rund 13 finanzielle dazu. Das ändert die Zusammensetzung der Input-Kategorie in der Analyse nach Zielkategorie (Tabelle `tab_goal_category`). **Umweltziele als Quote, Anteil oder Effizienz: Output oder Outcome? VORSCHLAG (18.12.2026):** Diese Ziele sind bisher uneinheitlich codiert. Stichwortsuche am 18.12.2026 (Recycling, Verwertung, Abfall, Effizienz, Wasser, Energie, nur Domäne E, Stand 2026-12-15): 45 Zeilen, davon 25 Output, 19 Outcome, 1 leer. Bennet und die SSRN-Fassung haben Quoten und Effizienzen eher als Output codiert, Simon 2025 eher als Outcome. Deshalb wechselt z. B. die Recyclingquote von Puma von Output (2023, 2024) auf Outcome (2025). Vorschlag: Anteile, die die Firma hauptsächlich durch eigene Einkaufs- oder Prozessentscheidungen festlegt (Ökostromanteil, Recycling- oder Verwertungsquote), sind Output. Mengen und Intensitäten, die von Produktionsvolumen, Nachfrage oder dem Verhalten anderer abhängen (Energie- und Wasserverbrauch, Emissionen, Abfallmengen, Abfall, Energie oder Wasser je Einheit), sind Outcome (Codebook 5.2: "subject to external influences", wie das Beispiel Scope-1-Emissionen). Folgen nach erster Durchsicht der Zielnamen (noch nicht an den Berichten geprüft): Continental Abfallverwertungsquote bleibt Output. Von Output auf Outcome voraussichtlich Schaeffler Abfalleffizienz 2025, Schaeffler Energieeffizienz 2024, Rational Energieeffizienz 2023 und 2024, Siltronic Wasserverbrauch 2023, K+S salzhaltiges Prozesswasser 2023 und 2024. Von Outcome auf Output voraussichtlich Puma Recycling 2025 (2 Zeilen), Siltronic Wasser-Recyclingrate 2025, GFT Anteil erneuerbarer Energie 2025, Gerresheimer Erneuerbare Energien 2023. Zusammen etwa 10 bis 15 Zeilen. Vor dem Umcodieren für jede Zeile im Bericht nachsehen, was gemessen wird ("Erneuerbare Energie" kann ein Anteil oder gebaute Leistung sein, z. B. PNE 2025). Entscheidung Christian und Heiko vor dem Einfrieren, danach alle Zeilen in einem Durchgang mit `2_8` ändern und die Regel in Codebook 5.2 aufnehmen. Bereits entschieden (Christian, 18.12.2026): Lebensmittelabfälle sind Outcome, HelloFresh 2024 (goal_id 1410) mit `2_8` von Output auf Outcome gesetzt, damit sind HelloFresh 2023 bis 2025 und METRO 2023 einheitlich |
| 0.3 | Neue Variablen, die beim Prüfen gleich mit erhoben werden (siehe 1.6) | ja, mindestens Zielwert und Vorjahres-Istwert |
| 0.4 | Korrigierte Standardfehler und Eikon-Kontrollvariablen in allen künftigen Fassungen | ja (Befunde bleiben, siehe `OPEN_ISSUES.md`) |
| 0.5 | Zielzeitschrift (beeinflusst Umfang und Schwerpunkt) | **Vorschlag 17.12.2026: Schmalenbach Journal of Business Research (SBUR)**, Strategie im Abschnitt "Zielzeitschrift" unten. Entscheidung Christian, Christina, Heiko |
| 0.6 | Prüfprotokoll für die Hiwis: wer prüft was, Quelle immer Vergütungsbericht mit Seitenzahl | Vorlage von Christian/Heiko |

**Codebook-Entwurf v1.1 (15.12.2026):** `ESG-Financial Gap/Codebook_EN_v1.1.docx` (Kopie im Repo seit 29.12.2026: `claude/codebook/`), neben v1.0, mit
nachverfolgten Änderungen (Autor "Claude") und 9 Kommentaren, die je Änderung sagen, ob sie entschieden,
vorgeschlagen oder vertagt ist. Inhalt: Stichtag Jahresbeginn (0.1, entschieden, Eikon-Liste vom
ersten Handelstag, 2. Januar), `year` = Leistungsjahr (0.2, entschieden 29.12.2026, Frage zu LTI-Tranchen mit der Tranchenregel erledigt),
Kostenziele vorerst Outcome mit Vermerk (0.2, damals vertagt, am 29.12.2026 als Input entschieden), Erreichung und Gewichte als Anteil (Angleichung
an die Daten seit `2_5`), `goal_id` nie neu nummerieren, Ziele zur Nachhaltigkeitsstrategie = ESG
(wie im Paper). Nach Entscheidung 0.2 Änderungen annehmen oder ablehnen und als v1.1 final speichern.
**Am 29.12.2026 nachgetragen** (nachverfolgt, Autor "Claude", Datum 29.12., neue Kommentare 9 bis 15,
Kommentare 0, 2, 3 und 5 aktualisiert): Jahresregel (zunächst abweichendes GJ = Jahr des GJ-Endes,
0.2 (2), am selben Tag umentschieden, siehe unten), 5.2 Umweltquoten und Lebensmittelabfälle (0.2 (3)), 5.3 `is_quantitative` nach bisheriger Praxis
(0.2 (1)), 5.5 LTI-Tranchen (0.2 (5) mit Präzisierung vom 28.12.), Zu- und Abschläge (0.2 (6)),
`achievement_pct` bei mehreren Vorstandsmitgliedern (0.2 (8)), `ESG_weight` und `weight_pct` als
Rohspalten ohne Auswertung (0.2 (7)). Danach am selben Tag: Leistungsjahr entschieden (Christian),
Kommentare 2 und 5 auf ENTSCHIEDEN gesetzt, Text unverändert (Sicherung davor:
`_alt/Codebook_EN_v1.1_vor_Leistungsjahr_2026-12-29.docx`). Danach Jahresregel umentschieden
(0.2 (2), Jahr des GJ-Beginns): Codebook vom Stand 15.12. neu aufgebaut ohne die Änderungen zum
GJ-Ende, der Text von v1.0 dazu bleibt, neu nur ein Satz zur Indexliste bei abweichendem GJ
(Kommentar 9), Kommentare 0, 2, 3 und 5 angepasst (Sicherung davor:
`_alt/Codebook_EN_v1.1_vor_GJ-Beginn_2026-12-29.docx`). Danach Kennzahl ohne offengelegten
Zielwert entschieden (0.2 (1), ergänzt): `is_quantitative` in Abschnitt 4 und 5.3 angepasst,
Kommentare 10 und 16 (Sicherung davor: `_alt/Codebook_EN_v1.1_vor_quantitativ_2026-12-29.docx`).
Danach Einzelziele, Teilziele und Modifikatoren (0.2 (9) bis (11)) und Kostenziele als Input
(0.2 (4)) entschieden: neuer Satz in Abschnitt 1, drei neue Absätze in Abschnitt 3, Kostenziele in
5.2 und bei `goal_category` auf Input, neuer Punkt in 5.4, Kommentare 8 und 15 (Sicherung davor:
`_alt/Codebook_EN_v1.1_vor_STI-Regeln_2026-12-29.docx`). Aus 0.2 ist im Codebook damit nichts mehr
offen. Stand: 67 nachverfolgte Änderungen, 17 Kommentare. Geprüft mit dem Validator des docx-Skills (alle
Änderungen nachverfolgt) und in Word geöffnet. Stand vom 15.12. gesichert als
`ESG-Financial Gap/_alt/Codebook_EN_v1.1_vor_2026-12-29.docx`.

## Phase 1: Datendatei prüfen und vervollständigen

Ziel: eine geprüfte, vollständige Masterdatei, aus der alle Zahlen des Papers kommen.

| # | Aufgabe | Wer | Fertig, wenn |
|---|---|---|---|
| 1.1 | **Prüfskript** `2_4_validate_master.py`: automatische Plausibilitätsregeln je Zeile (Index laut Eikon, Firma Mitglied zu Jahresbeginn, Dubletten, Erreichung im Wertebereich, `achievement_indicator` passt zu `achievement_pct`, `goal_domain` passt zu `is_ESG`, Gewichte summieren sich je Firma und Plan auf 100 %, Pflichtfelder gefüllt, Schreibvarianten). Schreibt eine Prüfliste neben die Masterdatei (verändert sie nicht) | **erledigt 09.12.2026** | Selbsttest bei jedem Lauf; erste Prüfliste: 273 Fehler, 748 Prüfen, 1.297 Entscheidung |
| 1.2 | **Spalte `review` abarbeiten**: negative Erreichungswerte, Text statt Zahl, fehlende Indizes, Nicht-Mitglieder, Firmen ohne Ziele bestätigen (390 Zeilen am 30.10.) | Bennet, Simon | Spalte `review` leer |
| 1.3 | **Indexzugehörigkeit und Stichprobe**: jede Firma je Jahr gegen die Eikon-Liste zu Jahresbeginn; Umsetzung von 0.1 (FY2024 nacherheben bzw. herausnehmen); Firmenwechsel (Umbenennung, Fusion, Delisting) dokumentiert | Hiwis, Prüfung Heiko | jedes Mitglied hat den Status "erhoben" oder "keine Ziele"; kein Nicht-Mitglied im Datensatz |
| 1.4 | **Fehlende Firmenjahre erheben**: MDAX 2025 (46 Platzhalter), übrige 28 Platzhalter | Hiwis | keine Zeile "NOCH ZU ERHEBEN" |
| 1.5 | **2024 an das Codebook angleichen**: `benchmark_type`, `has_baseline`, Regeln aus 0.2. Gewichte: weder `ESG_weight` noch `weight_pct` werden ausgewertet, also auch nicht angeglichen (Entscheidung 0.2 (7), 23.12.2026). `achievement_pct` bei mehreren Vorstandsmitgliedern nach 0.2 (8) | Hiwis | gleiche Variablen und Definitionen in allen drei Jahren |
| 1.6 | **Neue Variablen** (im selben Durchgang wie 1.2 bis 1.5): Zielwert (`target_value`, bisher nur 2025 zu 44 %), Vorjahres-Istwert der Kennzahl, Unter- und Obergrenze des Zielkorridors, Zielbetrag bzw. Gewicht in Euro, Quelle mit Seitenzahl | Hiwis | für jedes quantitative Ziel gefüllt oder als "nicht offengelegt" markiert |
| 1.7 | **Stichprobenprüfung und Inter-Rater-Reliabilität**: zufällige 15 % der Firmenjahre (Skript zieht die Stichprobe mit festem Seed) von einer zweiten Person blind neu codiert; Abweichungen klären; Kappa/Alpha je Variable | Hiwis, Auswertung Skript | Kennzahlen für die Methodensektion; Fehlerquote dokumentiert |
| 1.8 | Kontrollvariablen für die endgültige Stichprobe neu laden (`2_3`), Lücken klären | Christian | jedes Firmenjahr mit Kontrollvariablen |
| 1.9 | **Datenstand einfrieren**: Masterdatei als `..._Stand_<Datum>.xlsx` festschreiben, Prüfsumme in `OPEN_ISSUES.md`, Kopie in die Hessenbox; danach nur noch Korrekturen mit neuem Stand | Christian | `2_4` läuft ohne Funde; Stand dokumentiert |

## Phase 2: Analysen

Alle Analysen laufen auf dem eingefrorenen Stand, mit korrigierten Standardfehlern und
Eikon-Kontrollvariablen. Vor dem ersten Lauf der neuen Analysen (2.4) werden Gleichungen,
Stichproben und Erfolgskriterien in `claude/analysis_plan.md` festgehalten.

| # | Analyse | Zweck |
|---|---|---|
| 2.1 | Hauptergebnis neu: Basisregression je Jahr und gepoolt, ESG x Jahr | Stabilität des Befunds |
| 2.2 | Firmen-FE und Firma x Jahr-FE | Abstand innerhalb derselben Firma |
| 2.3 | Design-Befunde je Jahr (Tabellen 3 bis 7: quantitativ/qualitativ, Kategorie, Unterbereich, STI/LTI, Integration) | Robustheit; vorläufig: qualitative ESG-Ziele 2023 und 2025 häufiger "erreicht". **Erweiterung "Ermessen bei der Bewertung"** (qualitativ gegenüber quantitativ innerhalb desselben Firmenjahres, Häufung bei 100 %, Streuung): Plan in `analysis_plan.md`, Abschnitt A, geschrieben 17.12.2026 |
| 2.4 | **Neue Beiträge** (Hebel für ein B-Journal): (a) Schwierigkeit ex ante: Zielwert gegen Vorjahres-Istwert; (b) Ratcheting: werden ESG-Ziele nach Übererfüllung weniger angehoben?; (c) Bonuswirkung in Euro; (d) Übererfüllung vs. echte ESG-Leistung (ESG-Scores, CO2 aus `2_3`); (e) Auswahl der offengelegten Erreichung (Bounds) | Antwort auf "leicht erreichbar oder einfach gut?" |
| 2.5 | Marktbasierte Ziele vs. Marktumfeld je Jahr und Index | Test der Erklärung "schwaches Börsenjahr 2024" |
| 2.6 | Robustheit: nur DAX+SDAX (balanciert), Winsorisierung der Intensität, Logit vs. LPM, ohne Finanzfirmen (Verschuldung nicht vergleichbar), SSRN-Stichprobe vs. Stichtag Anfang 2024 | Ausreißer, Stichprobe, Definitionen |
| 2.7 | Prüfung der Ergebnisse durch eine unabhängige Durchsicht (Skill `auditor`) | Fehler vor dem Schreiben finden |

## Phase 3: Paper

| # | Aufgabe |
|---|---|
| 3.1 | Gliederung an die neuen Befunde anpassen (Abstimmung Christian, Christina, Heiko) |
| 3.2 | Daten- und Methodenteil: Panel, Stichtag, Codierung, Prüfprotokoll, Reliabilität, Kontrollvariablen, Clusterung |
| 3.3 | Tabellen nur aus Skripten: `7_2_sync_overleaf.py` kopiert die generierten Tabellen nach Overleaf; Zahlen im Text als Makros aus den Skripten |
| 3.4 | Ergebnisse und Diskussion neu schreiben, neue Beiträge aus 2.4 einbauen. Gewichte (0.2 (7)): Abschnitt "ESG Target Weighting and Target Achievement" mit `tab_a_esg_weight` streichen oder nur für 2024 behalten, Sätze zu den Gewichten in Executive Summary, Diskussion und Schluss anpassen (Abstimmung Christian, Christina, Heiko) |
| 3.5 | Literatur: Ratcheting- und Target-Setting-Literatur, sechs `% VERIFY`-Einträge prüfen, Michaely et al. (2024) vervollständigen |
| 3.6 | Fassung an die Zeitschrift anpassen, anonyme Fassung (`\blindreviewtrue`), Anschreiben |
| 3.7 | Prüfung vor Einreichung (Skill `pre-submission-audit`), Freigabe durch alle drei |

## Zielzeitschrift: Schmalenbach Journal of Business Research (Vorschlag 17.12.2026)

**Warum SBUR:**
- VHB-Rating 2024: B.
- Offizielles Journal von Schmalenbach-Gesellschaft und VHB.
- Open Access ohne Gebühren laut Springer.
- Double-blind, Einreichung über Editorial Manager.
- Themen ausdrücklich auch Accounting, Finance und Personal.
- Ein deutsches Sample mit Bewertung durch den Aufsichtsrat passt dort besser als in vielen
  internationalen Journals.

**So bekommen wir es hinein:**

1. **Positionierung.** Der Hauptbefund bleibt der Abstand zwischen ESG- und Finanzzielen. Er
   bekommt einen Rahmen mit zwei Stufen:
   - Zielsetzung (ex ante): Wie schwer ist das Ziel gesetzt?
   - Bewertung (ex post): Wie streng beurteilt der Aufsichtsrat?

   Qualitative Ziele gehören zur zweiten Stufe. Sie sind ein Baustein und nicht die Kernthese,
   denn der Test innerhalb desselben Firmenjahres erkennt erst Effekte ab etwa 17 Pp.
   (`analysis_plan.md` A.8). Vorläufig hält der ESG-Abstand auch unter nur quantitativen
   Zielen (22.5 Pp. mit Firma×Jahr-FE, `9_2`). Der Abstand entsteht also schon bei der
   Zielsetzung.
2. **Theorie neu (Abschnitt 2).**
   - Goal-Setting-Theorie für die Zielsetzung.
   - Subjektive Leistungsbewertung mit Milde und Zusammendrücken für die Bewertung (Moers
     2005, Bol 2011, beide noch in `library.bib` aufnehmen).
   - Managerial Power für das Motiv (Bebchuk, Fried und Walker, schon zitiert).

   Die Hypothesen werden aus dem Rahmen abgeleitet und vor den Ergebnissen formuliert.
3. **Panel als Kern.**
   - Drei Jahre: 2024 war kein Ausreißerjahr.
   - Vergleiche innerhalb derselben Firma und desselben Firmenjahres.
   - Korrigierte Standardfehler und Eikon-Kontrollen (`OPEN_ISSUES.md`).
4. **Neuheit sauber abgrenzen.** Nahe Arbeiten:
   - "ESG Overperformance?" (ECGI, schon zitiert).
   - "All Hat and No Cattle? ESG Incentives in Executive Compensation" (europäisches Panel,
     ESG-Kennzahlen meist im Ermessen, noch aufnehmen).
   - WTW (Praxisstudie: soziale und Governance-Kennzahlen meist qualitativ, höhere Auszahlung).

   Unser Beitrag liegt auf der Ebene der einzelnen Ziele: Vergleich innerhalb desselben
   Firmenjahres, Input/Output/Outcome, handcodiertes deutsches Panel 2023-2025.
5. **Glaubwürdigkeit der Daten.** Gutachter fragen danach. Deshalb gehören dazu:
   - Codebook im Online-Anhang.
   - Prüfprotokoll und Doppelcodierung mit Kappa (1.7, bisher nicht im Wochenplan, wird damit
     wichtiger).
   - Analyseplan mit Datum.
6. **Nutzen für die Praxis.** SBUR will Forschung für Wissenschaft und Praxis. Daraus ergeben
   sich Empfehlungen für Aufsichtsräte: Zielkorridore, quantifizierte ESG-Ziele und eine
   offengelegte Begründung der Bewertung. Bezug zu Aktiengesetz und DCGK herstellen
   (Vorschriften vor dem Zitieren prüfen).
7. **Formales vor der Einreichung prüfen.** Die Springer-Seite mit den Einreichungsregeln war
   für Claude nicht abrufbar. Im Browser nachsehen:
   - Längenvorgaben.
   - Abstract und JEL-Codes.
   - Pflichtangaben (Daten, Finanzierung, Interessen).
   - Umgang mit der SSRN-Vorfassung.

   Die anonyme Fassung über `\blindreviewtrue` (3.6) und die Prüfung vor der Einreichung mit
   dem Skill `pre-submission-audit` (3.7) sind ohnehin geplant.
8. **Reihenfolge.** Daten einfrieren (1.9), Analysen nach `analysis_plan.md` (2.1 bis 2.6),
   dann die Theorie neu und das Paper (Phase 3), danach eine unabhängige Durchsicht (2.7, 3.7)
   und die Einreichung. Den Einreichungstermin legen Christian, Christina und Heiko fest.

## Abhängigkeiten

```
Phase 0 (Entscheidungen) -> 1.1 Prüfskript -> 1.2-1.6 Hiwis (ein Durchgang je Firmenjahr)
                                           -> 1.7 Stichprobenprüfung -> 1.8 -> 1.9 Datenstand einfrieren
1.9 -> analysis_plan.md -> 2.1-2.6 -> 2.7 -> Phase 3
```

## Zeitplan (Stand 15.12.2026)

| Wann | Was | Wer | Fertig, wenn |
|---|---|---|---|
| **diese Woche, bis So 20.12.2026** | **Rohdatendatei fertig** (Phase 1): fehlende Firmenjahre erheben (Blöcke "NEU 2_6" im Stand 2026-12-15), Fehler aus der Prüfliste korrigieren (1.2 bis 1.5), Entscheidung 0.2 (Codebook) treffen (0.1 Stichtag: entschieden, Jahresbeginn). **Vor dem Einfrieren prüft Claude den Stand noch einmal** (`2_4` und Liste der verbleibenden Lücken, siehe `next_steps.md`, 17.12.2026), dann Datenstand einfrieren (1.9) | Christian und Heiko je 11 der 22 offenen Firmenjahre (Aufteilung in `next_steps.md`, Spalte `coded_by`), Heiko außerdem Korrekturen, Entscheidungen Christian/Christina/Heiko | `2_4` meldet keine Fehler mehr; eingefrorener Stand in der Hessenbox |
| nächste Woche, 21.12. bis 27.12.2026 | **Analysen** (Phase 2): Kontrollvariablen neu laden (1.8), `analysis_plan.md`, dann 2.1 bis 2.6 auf dem eingefrorenen Stand | Christian | Tabellen aus Skripten; Befunde in `OPEN_ISSUES.md`/`next_steps.md` |
| danach (ab KW 1/2027) | **Paper umschreiben und verbessern** (Phase 3) auf Grundlage der neuen Ergebnisse | Christian, Christina, Heiko | Fassung zur gemeinsamen Durchsicht |

Offen und nicht im Wochenplan: die Stichprobenprüfung mit 15 % Doppelcodierung (1.7) und die
neuen Variablen (1.6, z. B. Zielwert, Vorjahres-Istwert). Sie laufen parallel oder nach dem
Einfrieren als Korrektur mit neuem Stand. Die Fälle "Entscheidung" in der Prüfliste (1.417)
lassen sich erst nach 0.1 und 0.2 auflösen.

## Arbeitsweise

- Paper: Overleaf-Projekt `6ae48b0c7788557907bcc2fd`. Code: GitHub `ChristianLudwig2025/ESG---Financial-Gap`.
- Daten nur in der Hessenbox und lokal, nie auf GitHub (lizenzierte Refinitiv-Variablen).
- Die Hiwis korrigieren nur die Masterdatei; jede Änderung mit Quelle (Bericht, Seite).
- Zahlen im Paper kommen nur aus Skripten. Tabellen werden generiert, nie abgetippt.
- Vorläufige Ergebnisse tragen den Hinweis "vorläufig", bis 1.9 erledigt ist.
