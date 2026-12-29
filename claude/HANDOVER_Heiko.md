# Übergabe an Heiko

Stand: 30.10.2026 (Christian). Was du brauchst, um während Christians Urlaub weiterzuarbeiten.

## Worum es geht

Wir bauen die SSRN-Fassung (FY2024) zu einem Panel FY2023-FY2025 aus. Die neuen Jahre haben
Bennet (FY2023 alle drei Indizes, SDAX 2025) und Simon (DAX 2025) erhoben. MDAX 2025 fehlt noch.
Den Gesamtplan findest du in `claude/PROJECT_PLAN.md`.

## Wo was liegt

| Was | Wo |
|---|---|
| Paper (live) | Overleaf-Projekt `https://www.overleaf.com/project/6ae48b0c7788557907bcc2fd` |
| Code | GitHub `ChristianLudwig2025/ESG---Financial-Gap` (privat), lokal `ESG-Financial Gap/esg_gap_repo/` |
| **Gemeinsame Rohdatendatei** | `ESG-Financial Gap/Rohdaten_final/ESG_Ziele_Panel_2023-2025_Stand_2026-10-30.xlsx` |
| Ursprungsdateien der Hiwis | `ESG-Financial Gap/Rohdaten/` (nicht mehr verändern) |
| Codierregeln | Im Repo: `claude/codebook/Codebook_EN.docx` (v1.0) und der Entwurf mit nachverfolgten Änderungen `claude/codebook/Codebook_EN_v1.1.docx` (15.12.2026, am 29.12.2026 um die Entscheidungen vom 21., 23. und 28.12.2026 ergänzt). Bis zur Annahme des Entwurfs gilt der Wortlaut in `PROJECT_PLAN.md` 0.2. Originale im Projektordner `ESG-Financial Gap/` |
| Offene Fragen | `claude/OPEN_ISSUES.md` |
| Was welches Skript macht | `claude/pipeline_map.md` |

Daten liegen nicht auf GitHub. Sie enthalten lizenzierte Refinitiv-Variablen. Die geteilte Kopie
liegt in der Hessenbox im Ordner "ESG - Financial Gap" (next.hessenbox.de).

## Die gemeinsame Rohdatendatei

Drei Blätter:
- **Ziele:** alle 2.739 Ziele aus 2023-2025 in einer Tabelle, mit ISIN und dem Index zu
  Jahresbeginn laut Eikon (`index`) neben dem codierten Index (`index_coded`). Dazu 9 Zeilen
  für Firmen ohne offengelegte Ziele und 74 Platzhalter "NOCH ZU ERHEBEN" (davon 46 MDAX 2025).
  Die Spalte **`review`** nennt zu jeder Zeile, was zu prüfen oder zu korrigieren ist (390 Zeilen).
- **Firmenjahre:** jedes Indexmitglied je Jahr mit Status (Ziele erhoben, keine Ziele,
  noch zu erheben, nicht Mitglied).
- **Legende:** Bedeutung der Spalten.

Ab jetzt wird **nur noch diese Datei** korrigiert und ergänzt. Das Skript `2_2` überschreibt sie
nicht, wenn sie existiert, und `2_1` liest sie automatisch, sobald sie da ist.

Konvention in der Spalte `goal`:
- **"keine Ziele offengelegt"**: Firmenjahr ohne offengelegte Ziele.
- **leer**: Platzhalter, noch zu erheben. Beim Erheben die Zeile ausfüllen und für jedes
  weitere Ziel eine Zeile darunter einfügen (Firma, Jahr, ISIN übernehmen).
- Nach jeder Korrektur den Text in `review` löschen.

## Vorläufige Ergebnisse (vor Korrekturen, ohne MDAX 2025)

Skripte `Codes/9_checks/9_1_*` und `9_2_*`. FY2024 reproduziert die SSRN-Zahlen exakt.

- **Der ESG-Vorsprung hält in allen Jahren.** Anteil erreichter Ziele ESG vs. finanziell:
  2023 85 % vs. 62 %, 2024 80 % vs. 52 %, 2025 80 % vs. 49 %. Regressionsabstand 20 bis 31
  Prozentpunkte, überall p < 0,01.
- **Er hält auch innerhalb derselben Firma** (Firmen-FE) und **unter rein quantitativen Zielen**.
- **Quantitativ vs. qualitativ innerhalb ESG:** qualitative ESG-Ziele werden 2023 und 2025
  deutlich häufiger als erreicht gemeldet (97 % vs. 80 %, 91 % vs. 76 %), 2024 kaum. Bei der
  Erreichungsintensität kein Unterschied. Das ändert die Aussage der SSRN-Fassung.
- **Marktbasierte Ziele** schneiden 2024 und 2025 schlecht ab, 2023 nicht. Das stützt die
  Erklärung über das Börsenumfeld.
- **ESG x LTI** bei der Intensität in allen Jahren positiv (gepoolt +21 Pp., p < 0,01).
- **Integration (Tabelle 7)** ist 2023 auffällig, vermutlich eine Codierungsfrage.

## To-do

### Entscheidungen (mit Christina)
- [x] **Stichprobe 2024: ENTSCHIEDEN 15.12.2026, Stichtag Jahresbeginn** (siehe `PROJECT_PLAN.md` 0.1).
      Ursprünglicher Stand: Die SSRN-Stichprobe entspricht der Indexzusammensetzung Anfang 2025,
      nicht Anfang 2024 (Details in `OPEN_ISSUES.md`). Empfehlung: auf Anfang 2024 umstellen
      (17 Firmen nacherheben, 11 herausnehmen, Index aus der Mitgliederliste).
- [ ] **Codebook:** Integration (additiv/faktoriell/Zu-/Abschlag/"Keine"/"Multiplikativ",
      auch für finanzielle Ziele?), strenge `is_quantitative`-Regel auch für 2024?,
      kombinierte Domänen ("E,S,G"), Jahreszuordnung: `year` = Leistungsjahr des Ziels (entschieden 29.12.2026),
      nicht Jahr des Berichts (BayWa berichtet im Bericht 2024 die Bonusziele 2023; Details in
      `PROJECT_PLAN.md` 0.2). Außerdem: Kostenziele (Kostenbudget, Fixkosten, Personalkosten,
      IT-Budget) als Input statt Outcome? **Entschieden 29.12.2026: Input** (am 15.12. vertagt,
      bis dahin Outcome mit Vermerk "Kandidat Input (Entscheidung 0.2)" in `comments`); betroffen
      rund 13 Zeilen, Liste in `PROJECT_PLAN.md` 0.2, Umcodieren nach der Zusammenführung.
      Ebenfalls entschieden 29.12.2026: Einzelziele, Teilziele und Modifikatoren im STI
      (`PROJECT_PLAN.md` 0.2 (9) bis (11), Codebook Abschnitt 3). **Entwurf `claude/codebook/Codebook_EN_v1.1.docx` liegt vor**
      (nachverfolgte Änderungen und Kommentare): bitte durchsehen, nach Entscheidung annehmen/ablehnen.
- [ ] **Zielzeitschrift** festlegen.
- [x] Datenablage: Hessenbox "ESG - Financial Gap".

### Daten (Hiwis, in der gemeinsamen Datei)
- [ ] **Heiko: deine 11 offenen Firmenjahre erheben** (Filter `coded_by` = "Heiko"), bis So 20.12.2026.
      Aufteilung und Hinweise in `next_steps.md` ("Nachricht an Heiko", 15.12.2026).
- [ ] Spalte `review` abarbeiten, u. a.: negative Erreichungswerte (ABOUT YOU EBITDA -1,32;
      Zalando -0,1), Text statt Zahl ("97,12%%", ">100%", "Review"), fehlende Indizes
      (Linde, Software AG, DWS 2023), Porsche AG DAX 2025, 2 qualitative finanzielle Ziele 2023.
- [ ] Nicht-Mitglieder prüfen: ABOUT YOU, TAKKT, Friedrich Vorwerk, MBB, Encavis (2025).
- [ ] Firmen ohne Ziele bestätigen (Platzhalterzeilen ohne `goal`).
- [ ] **MDAX 2025 erheben** (46 Platzhalter; 4 MDAX-Firmen stehen schon in anderen Blättern).
- [ ] Die übrigen 28 "NOCH ZU ERHEBEN"-Zeilen (davon 17 für 2024, abhängig von der Entscheidung).
- [ ] 15 % doppelt codieren (Inter-Rater-Reliabilität).

### Code
- [x] `2_1` liest die gemeinsame Datei.
- [x] Eikon-Skript für Kontrollvariablen je Firmenjahr (per ISIN): `Codes/2_build/2_3_download_controls.py`
      (09.12.2026, läuft nur von Hand am Eikon-Rechner). Umsatz, Verschuldung, TRBC-Sektor,
      ESG-Scores und CO2 (Scope 1/2) für FY2021-2025, verzögert je Firmenjahr; 492 von 494
      Firmenjahren vollständig. Der Abgleich fand Fehler in den SSRN-Kontrollvariablen
      (DHL/Telekom und Fresenius/FMC vertauscht, 15 Firmen nicht verzögert), siehe `OPEN_ISSUES.md`.
- [x] Python-Replikation FY2024 (Tabellen 1-7, A1-A9): `Codes/3_main/3_1_ssrn_replication_fy2024.py`
      (09.12.2026). **Wichtig:** Die SSRN-Standardfehler beruhen auf einer falschen
      Cluster-Zuordnung im R-Code. Korrigiert ändern sich die Sterne bei 10 von 90 Koeffizienten.
      Kein ESG-Haupteffekt verliert an Signifikanz. Die ESG x MDAX/SDAX-Interaktionen (Tabelle 2)
      werden insignifikant. Details und weitere Tabellenfehler in `OPEN_ISSUES.md`.
- [ ] Entscheidung korrigierte Standardfehler, dann generierte Tabellen nach Overleaf.
- [x] Prüfskript `Codes/2_build/2_4_validate_master.py` (09.12.2026): prüft die Masterdatei, schreibt
      `Rohdaten_final/Pruefliste_<Stand>_geprueft_<Datum>.xlsx` (Blatt "Je Zeile" = Text für `review`).
      Ablauf für die Hiwis: Fehler zuerst, dann Pruefen; "Entscheidung" erst nach Phase 0. Nach Korrekturen
      Skript neu laufen lassen. Erster Lauf: 273 Fehler, 748 Pruefen, 1.297 Entscheidung.
- [ ] Panel-Analysen laut Projektplan Phase 2 (erst nach dem Einfrieren der Daten).

### Paper
- [ ] Michaely et al. (2024) ergänzen, `% VERIFY`-Einträge in `library.bib` prüfen.
- [ ] Clustering in Tabelle A6 klären.

## So läuft die Pipeline

```
cd esg_gap_repo
uv venv && uv pip install -r requirements.txt
.venv/Scripts/python.exe Codes/run_all.py
```
`2_0` (Eikon-Download) läuft nicht in `run_all.py`, nur von Hand an einem Rechner mit Eikon.
Die Eikon-Liste liegt bereits vor. Jedes Skript druckt am Ende, was es gelesen, geprüft und
geschrieben hat, und bricht ab, wenn eine Prüfung fehlschlägt.
