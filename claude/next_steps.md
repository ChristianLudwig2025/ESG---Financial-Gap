# Next steps

## Nachricht von Heiko an Christian: seine 11 Firmenjahre sind fertig (19.12.2026)

Heiko hat alle Daten für seine 11 Firmenjahre eingetragen (`coded_by` = "Heiko") und lädt die
neue Datei in die Hessenbox hoch. Bei neu eingefügten Zeilen hat er die `goal_id` frei gelassen,
und Zeilen mit `goal_id` hat er nicht gelöscht, damit die Nummerierung nicht wieder
durcheinandergerät. Zu löschende Zeilen sind rot markiert.

| Firmenjahr | Heikos Anmerkung | Noch zu tun (Christian) |
|---|---|---|
| Vitesco Technologies 2023 | Ziele erfasst | `goal_id` für die neuen Zeilen vergeben |
| Vitesco Technologies 2024 | eine Zeile (mit `goal_id`) muss gelöscht werden, rot markiert | Zeile löschen (`2_7`) |
| CompuGroup Medical 2024 | 3 Zeilen (mit `goal_id`) müssen gelöscht werden, rot markiert | Zeilen löschen (`2_7`) |
| Covestro 2024 | eingetragen, keine besondere Anmerkung | |
| IONOS 2024 | eingetragen, keine besondere Anmerkung | |
| MorphoSys 2024 | keine Daten gefunden, MorphoSys wurde übernommen | |
| Grand City Properties 2024 | eine Zeile braucht noch eine `goal_id` | `goal_id` vergeben |
| SYNLAB 2024 | nach der Übernahme keine Daten veröffentlicht | |
| Nexus 2025 | Vergütungsbericht noch nicht veröffentlicht | |
| Verbio 2024 | keine detaillierten Ziele veröffentlicht | |
| Verbio 2025 | detaillierte Ziele eingetragen | `goal_id` für die neuen Zeilen vergeben |

Hinweis: `2_4` meldet die Zeilen ohne `goal_id` als Fehler S01, bis die Nummern vergeben sind
(nächste freie Nummer nach 3219, Stand 18.12.2026). Die rot markierten Zeilen erkennt kein
Skript, sie müssen per `goal_id` mit `2_7` gelöscht werden.

## Vor dem Einfrieren: Claude prüft den Stand noch einmal (Christian, 17.12.2026)

Christian und Heiko tragen bis etwa Ende der Woche die restlichen Werte ein. Danach, und bevor
eingefroren wird (1.9), prüft Claude den neuesten Stand noch einmal. Anstoß: Christian sagt
Bescheid, sobald die Datei fertig und geschlossen ist.

Was Claude dann tut:

1. `2_4` auf den neuesten Stand laufen lassen und die Prüfliste nach Regel und Person
   zusammenfassen.
2. Eine Liste dessen, was noch fehlt:
   - offene Blöcke "NEU 2_6" je Firmenjahr und `coded_by`;
   - Platzhalter und leere `goal`;
   - nicht leere `review`;
   - die 9 früheren "keine Ziele"-Zeilen mit geleertem `goal`;
   - BayWa 2024;
   - Sartorius `achievement_pct` = 1219 und andere Werte über 2.5;
   - offene Kommentare "Kandidat Input (Entscheidung 0.2)".
3. Folgende Punkte prüfen, die der Analyseplan voraussetzt (`analysis_plan.md`, Abschnitt A):
   - Füllgrad und Werte von `has_corridor`: Am 17.12. waren 349 von 945 quantitativen
     ESG-Zielen leer, die Werte gemischt, und 59 qualitative Ziele hatten Korridor = 1.
   - einheitliche Werte in `is_quantitative`;
   - Jahresregel für abweichende Geschäftsjahre (METRO, SGL gegenüber BayWa).
4. Die Stichprobe für die Prüfung V1 vorbereiten: 30 qualitative ESG-Ziele mit genau 1.0,
   fester Seed. Bei ihnen wird gegen den Bericht geprüft, ob 100 % dort steht oder ob es aus
   "erfüllt" übersetzt wurde.

**Christians 11 Firmenjahre sind fertig (18.12.2026)**, eingetragen mit `2_8`, `2_7` und dem
neuen `2_9_insert_rows.py` (fügt Zeilen mit Inhalt unter einer bestehenden Zeile ein; Protokoll
`Rohdaten_final/Einfuegungen.csv`). In allen Blöcken mit `coded_by` = Christian ist `review` leer.
Stand danach: 3.182 Zeilen, höchste `goal_id` 3219.
- "keine Ziele offengelegt" (eine Zeile, Grund in `comments`, Quelle mit Seite): METRO 2025,
  Suse 2023, Vantage 2023 (delisted, kein Vergütungsbericht), Varta 2023 und 2024 (Bericht
  angekündigt, nie erschienen), Encavis 2024 (delisted), Sto 2024 (KGaA, nur Auslagenersatz).
- Telefónica 2024: kein Vergütungsbericht (Delisting 18.04.2024), aber Ziele und Gewichte im
  Geschäftsbericht 2024, S. 59 (ESRS GOV-3). Auf Christians Wunsch mit 7 Zeilen eingetragen,
  Zielerreichung n.a. Gewichte relativ zu ganz Bonus I, daher STI-Summe 0,70 (30 % Konzernkomponente
  ohne Inhalt); `2_4` wird das melden. Die drei finanziellen STI-Kriterien sind nicht benannt und
  stehen als eine Sammelzeile (0,56).

Beim Prüfen vor dem Einfrieren zusätzlich ansehen:
- Telefónica 2023 (Bennet, "Kein Vergütungsbericht"): Laut Geschäftsbericht 2023, S. 9 gab es auch
  2023 Bonusziele (Kunden, CO2, Frauenanteil). Gleich behandeln wie 2024?
- Nur mit Christians Okay ändern: METRO 2024 Erreichung in Prozent statt Anteil, `source` und
  `weight_pct` leer; Sto Firmenname uneinheitlich und `goal` in Bennets Zeilen 2023/2025 leer;
  Encavis 2024 Firmenname "GmbH" statt "AG", Kommentar 2025 nennt falsches Delisting-Datum.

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

## Nachricht an Heiko: offene Firmenjahre aufteilen (Christian, 15.12.2026 nachmittags)

Hallo Heiko, es fehlen noch 22 Firmenjahre (102 vorbereitete Zeilen). Wir teilen sie auf, jeder
macht 11, damit die Rohdaten bis **So 20.12.2026** fertig sind. Die Firmenjahre, bei denen
vermutlich keine Ziele dazukommen, sind gleichmäßig verteilt (je 2).

**Aktuelle Datei:** `ESG_Ziele_Panel_2023-2025_Stand_2026-12-15.xlsx.xlsx` (Christians
Zwischenstand, Hessenbox; ersetzt den Hinweis oben "nur noch Stand 2026-12-15 bearbeiten").
Deine Zeilen findest du mit Filter `coded_by` = "Heiko" (in `review` steht noch "NEU 2_6 ...").

| Heiko (11) | Zeilen | Christian (11) | Zeilen |
|---|---|---|---|
| Vitesco Technologies 2023 | 6 | Suse 2023 | 6 |
| Vitesco Technologies 2024 | 6 | Vantage Towers 2023 (2023 delistet) | 1 |
| CompuGroup Medical 2024 | 6 | Varta 2023 | 6 |
| Covestro 2024 | 6 | Varta 2024 | 6 |
| IONOS 2024 | 6 | SGL Carbon 2024 | 6 |
| MorphoSys 2024 | 4 | Encavis 2024 | 4 |
| Grand City Properties 2024 | 3 | METRO 2024 | 7 |
| SYNLAB 2024 | 7 | Pfeiffer Vacuum 2024 | 5 |
| Nexus 2025 | 6 | METRO 2025 | 7 |
| Verbio 2024 (vermutlich keine Ziele) | 1 | Sto 2024 (vermutlich keine Ziele) | 1 |
| Verbio 2025 (vermutlich keine Ziele) | 1 | Telefonica Deutschland 2024 (vermutlich keine Ziele) | 1 |

Die Zeilenzahl je Block ist geschätzt (Ziele derselben Firma im Nachbarjahr). Beim Eintragen:
- überzählige Zeilen löschen, fehlende darunter einfügen; neue Zeilen bekommen die nächste
  freie `goal_id` (derzeit höchste: 3219, Stand 18.12.2026). Vorsicht beim Herunterziehen in Excel: Excel zählt
  dabei goal_id, ISIN und Jahr hoch (ist heute bei BayWa/ADTRAN passiert, korrigiert).
- Erreichung als Anteil eintragen (150 % = 1,5).
- `source`: URL des Vergütungsberichts mit Seitenzahl (kein Pfad auf dem eigenen Rechner).
- Keine Ziele oder kein Bericht: `goal` = "keine Ziele offengelegt", Grund in `comments`.
- Jahr = Leistungsjahr des Ziels (Vorschlag, siehe `Codebook_EN_v1.1.docx`): Wer nach Zufluss
  berichtet, zeigt im Bericht t die Ziele für t-1.
- Wenn ein Block fertig ist, `review` leeren.

**Nicht gleichzeitig in derselben Datei arbeiten**, sonst gibt es zwei Fassungen. Entweder
nacheinander (hochladen, Bescheid sagen) oder jeder ändert in seiner Kopie nur seine eigenen
Blöcke, dann führen wir die beiden Dateien per Skript zusammen.

Heute nachmittags schon erledigt (Skripte `2_7`, `2_8`, Protokolle in `Rohdaten_final/`):
Bennets drei BayWa-2023-Zeilen gelöscht (durch Christians Codierung ersetzt), doppelte goal_ids
und zwei ISINs bei BayWa/ADTRAN korrigiert, drei BayWa-Erreichungen von Prozent auf Anteil.
Außerdem hatte das Skript `2_6` heute Morgen 23 Hyperlinks in `source` auf falsche Zeilen
verschoben (Werte waren nicht betroffen); ist behoben.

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
