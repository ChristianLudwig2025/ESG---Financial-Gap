# Next steps

## Nachricht an Heiko: Durchsicht der Markierungen (Christian, 29.12.2026)

Hallo Heiko,

die Masterdatei für die Schlussprüfung liegt jetzt in der Hessenbox:
**ESG_Ziele_Panel_2023-2025_Stand_2026-12-15.xlsx.xlsx**. Achte auf die doppelte Endung, die Datei
mit einfachem .xlsx ist ein alter Stand.

Neu ist Folgendes: Claude hat für alle Firmenjahre die LTI-Tranchen nachgeprüft. Dabei sind 1.187
Ziele aus weiteren Tranchen dazugekommen. Nach unserer Regel (PROJECT_PLAN 0.2 (5)) zählt jede
Tranche, deren Zeitraum das Jahr enthält, und identische Ziele stehen nur einmal drin. Dazu kommen
markierte Abweichungen und möglicherweise überzählige Zeilen. Die neue letzte Spalte
**final_review** sagt, wer welche Firma prüft. Firmen, die du selbst kodiert hast, prüfe ich, und
umgekehrt.

**Dein Teil:** 87 Firmen. Das sind 594 neue Zeilen, 625 bestehende Zeilen mit Markierung und 162
Vorschläge im Blatt "Fehlende Ziele (Vorschlag)". Die Liste der Firmen steht unten.

**So geht's:**
1. Lade die Datei herunter, speichere sie als eigene Kopie (z. B. mit "_Heiko" am Ende) und
   bearbeite sie in Excel am Rechner, nicht im Browser. So bleiben Notizen und Links erhalten.
2. Filtere final_review auf "Heiko" und ändere nur diese Zeilen. Ich arbeite parallel in meiner
   Kopie, Claude führt danach beide je Firma zusammen.
3. Die Begründung steht jeweils in der Notiz (rotes Dreieck, bei ganzen Zeilen an der Zelle goal).
   Was die Farben bedeuten, steht im Blatt Legende.
4. **Orange Zellen:** Übernimm den Vorschlag oder lass den Wert stehen. Entferne danach die
   Füllfarbe.
5. **Rote oder hellrote Zeilen:** Zum Behalten entfernst du die Füllfarbe. Zum Streichen lässt du
   die Farbe stehen und schreibst "STREICHEN:" an den Anfang von comments. Bitte keine Zeilen von
   Hand löschen, sonst verschieben sich die Hyperlinks.
6. **Vorschläge:** Trag im Blatt "Fehlende Ziele (Vorschlag)" in der Spalte Entscheidung ja oder
   nein ein.

Wenn du fertig bist, lade deine Kopie bitte wieder hoch und sag mir kurz Bescheid. Claude
protokolliert dann alle Änderungen gegen die Sicherung, löscht die gestrichenen Zeilen und fügt die
angenommenen Vorschläge ein.

Danke dir!
Christian

### Aufteilung je Firma (aus `Aufteilung_final_review_2026-12-29.csv`, Stand 29.12.2026)

"neu" = hellrote Zeilen aus dem Tranchenlauf, "bestehend" = schon vorher vorhandene Zeilen mit
offener Markierung (orange oder rot), "Vorschläge" = Zeilen im Blatt "Fehlende Ziele (Vorschlag)".
Alle Jahre einer Firma liegen bei derselben Person.

**Heiko: 87 Firmen, 594 neue Zeilen, 625 bestehende Zeilen, 162 Vorschläge** (davon 8 Firmen wegen Vier-Augen-Regel fest zugeordnet, mit * markiert)

| Firma | neu | bestehend | Vorschläge |
|---|---:|---:|---:|
| 1&1 AG | 0 | 4 | 1 |
| ABOUT YOU HOLDING SE | 0 | 6 | 0 |
| Adidas AG | 0 | 8 | 1 |
| ADTRAN Holdings Inc * | 6 | 0 | 0 |
| Allianz SE | 9 | 16 | 6 |
| ALZCHEM GROUP AG | 0 | 3 | 0 |
| Atoss Software SE | 6 | 4 | 4 |
| Bayer AG | 23 | 16 | 9 |
| BayWa AG * | 1 | 1 | 0 |
| Bechtle AG | 5 | 9 | 4 |
| Beiersdorf AG | 15 | 23 | 9 |
| Bilfinger SE | 1 | 4 | 0 |
| BMW AG | 0 | 12 | 6 |
| CropEnergies AG | 1 | 3 | 0 |
| CTS Eventim AG & Co. KGaA | 2 | 5 | 0 |
| Delivery Hero SE | 4 | 7 | 1 |
| Deutsche Bank AG | 3 | 12 | 5 |
| Deutsche Börse AG | 16 | 12 | 5 |
| DEUTSCHE PFANDBRIEFBANK AG | 1 | 10 | 7 |
| Deutsche Telekom AG | 10 | 15 | 8 |
| Deutsche Wohnen SE | 2 | 6 | 0 |
| Deutz AG | 17 | 4 | 0 |
| DIC Asset AG | 0 | 2 | 0 |
| DOUGLAS AG | 0 | 5 | 0 |
| DRAEGERWERK AG & CO KGAA | 5 | 8 | 20 |
| E.ON SE | 6 | 7 | 2 |
| ELMOS SEMICONDUCTOR SE | 0 | 4 | 1 |
| Encavis AG * | 1 | 2 | 0 |
| Fielmann Group AG | 1 | 4 | 0 |
| FORMYCON AG | 2 | 2 | 0 |
| Fraport AG | 4 | 13 | 1 |
| Fresenius Medical Care AG | 14 | 11 | 1 |
| Fuchs SE | 1 | 6 | 4 |
| GEA Group AG | 11 | 9 | 1 |
| Gerresheimer AG | 23 | 12 | 0 |
| HAMBORNER REIT AG | 10 | 4 | 3 |
| Hannover Rück SE | 6 | 8 | 4 |
| HEIDELBERGER DRUCKMASCHINEN AG | 13 | 18 | 5 |
| Hensoldt AG | 15 | 4 | 0 |
| Hochtief AG | 10 | 3 | 0 |
| HORNBACH HOLDING AG & CO KGAA | 4 | 21 | 1 |
| Hugo Boss AG | 13 | 7 | 0 |
| Jenoptik AG | 8 | 24 | 1 |
| JOST Werke SE | 0 | 6 | 0 |
| Jungheinrich AG | 9 | 3 | 0 |
| Klöckner & Co SE | 0 | 12 | 0 |
| Knorr-Bremse AG | 8 | 6 | 3 |
| Kontron AG | 4 | 6 | 3 |
| Krones AG | 12 | 13 | 0 |
| KWS SAAT SE & Co. KGaA | 5 | 7 | 1 |
| Lanxess AG | 9 | 2 | 0 |
| LEG Immobilien AG | 18 | 6 | 0 |
| Linde | 4 | 0 | 5 |
| Medios AG | 0 | 8 | 1 |
| Mercedes-Benz Group AG | 3 | 11 | 0 |
| METRO AG * | 22 | 7 | 1 |
| MLP SE | 0 | 2 | 0 |
| Nagarro SE | 0 | 4 | 0 |
| Nemetschek SE | 4 | 15 | 8 |
| Pfeiffer Vacuum Technology AG * | 9 | 0 | 0 |
| PNE AG | 6 | 9 | 0 |
| Puma SE | 2 | 10 | 8 |
| Redcare Pharmacy N.V. | 0 | 8 | 0 |
| Rheinmetall AG | 4 | 6 | 0 |
| RWE AG | 12 | 14 | 4 |
| SAF-HOLLAND SE | 5 | 5 | 1 |
| SAP SE | 16 | 11 | 0 |
| SECUNET SECURITY NETWORKS AG | 14 | 5 | 0 |
| SFC Energy AG | 6 | 13 | 0 |
| SGL Carbon SE * | 11 | 7 | 0 |
| Sixt SE | 0 | 8 | 0 |
| Software AG | 0 | 1 | 0 |
| Stabilus SE | 9 | 6 | 0 |
| Sto SE & Co. KGaA * | 2 | 2 | 1 |
| STRATEC SE | 8 | 5 | 1 |
| Ströer SE & Co. KGaA | 7 | 6 | 0 |
| SUEDZUCKER AG | 9 | 3 | 1 |
| Symrise AG | 4 | 11 | 5 |
| Süss Microtec SE | 17 | 1 | 0 |
| TAKKT AG | 1 | 3 | 0 |
| Telefonica Deutschland Holding AG * | 10 | 0 | 8 |
| Traton SE | 4 | 3 | 1 |
| TUI AG | 3 | 6 | 0 |
| VOSSLOH AG | 14 | 4 | 0 |
| Wacker Neuson SE | 13 | 7 | 0 |
| Zalando SE | 38 | 6 | 0 |
| ZEAL Network | 3 | 3 | 0 |

**Christian: 91 Firmen, 593 neue Zeilen, 624 bestehende Zeilen, 162 Vorschläge** (davon 14 Firmen wegen Vier-Augen-Regel fest zugeordnet, mit * markiert)

| Firma | neu | bestehend | Vorschläge |
|---|---:|---:|---:|
| Adesso SE | 3 | 4 | 0 |
| Adtran Networks SE | 4 | 6 | 0 |
| Airbus SE * | 4 | 8 | 0 |
| Aixtron SE | 20 | 8 | 5 |
| Amadeus Fire AG | 2 | 3 | 2 |
| Aroundtown S.A. | 4 | 5 | 0 |
| Aurubis AG | 3 | 8 | 3 |
| AUTO1 Group SE | 11 | 3 | 1 |
| BASF SE | 16 | 6 | 5 |
| Basler AG | 0 | 2 | 0 |
| Befesa S.A. | 13 | 8 | 0 |
| Borussia Dortmund GmbH & Co. KGaA | 0 | 1 | 0 |
| Brenntag SE | 20 | 4 | 4 |
| Cancom SE | 3 | 4 | 0 |
| Carl Zeiss Meditec AG | 4 | 7 | 1 |
| CECONOMY AG | 7 | 16 | 0 |
| CEWE COLOR HOLDING AG | 13 | 2 | 2 |
| Commerzbank AG | 0 | 12 | 14 |
| CompuGroup Medical SE & Co. KGaA * | 2 | 3 | 0 |
| Continental AG | 17 | 13 | 0 |
| Covestro AG * | 9 | 0 | 0 |
| Daimler Truck Holding AG | 8 | 9 | 1 |
| DERMAPHARM HOLDING SE | 3 | 2 | 0 |
| DEUTSCHE BETEILIGUNGS AG | 2 | 2 | 0 |
| DEUTSCHE EUROSHOP AG | 2 | 1 | 0 |
| Deutsche Lufthansa AG | 12 | 8 | 0 |
| DHL Group AG (ex Deutsche Post) | 8 | 6 | 2 |
| DWS Group GmbH & Co. KGaA | 12 | 19 | 3 |
| Dürr AG | 11 | 1 | 0 |
| Eckert & Ziegler SE | 2 | 2 | 5 |
| ENERGIEKONTOR AG | 0 | 4 | 16 |
| Evonik Industries AG | 3 | 9 | 2 |
| Evotec SE | 12 | 6 | 1 |
| Flatexdegiro AG | 3 | 11 | 8 |
| Freenet AG * | 7 | 6 | 0 |
| Fresenius SE & Co. KGaA | 11 | 11 | 0 |
| GFT TECHNOLOGIES SE | 4 | 12 | 2 |
| Grand City Properties S.A. * | 3 | 1 | 1 |
| Grenke AG | 9 | 14 | 8 |
| Heidelberg Materials AG | 10 | 12 | 7 |
| Hella GmbH & Co. KGaA | 13 | 14 | 5 |
| HelloFresh SE | 12 | 4 | 0 |
| Henkel AG & Co. KGaA | 9 | 16 | 0 |
| Hypoport SE | 0 | 6 | 0 |
| INDUS HOLDING AG | 6 | 5 | 0 |
| Infineon AG | 4 | 9 | 1 |
| IONOS Group SE * | 0 | 1 | 0 |
| K+S AG | 15 | 9 | 3 |
| Kion Group AG * | 10 | 9 | 0 |
| KSB SE & Co. KGaA | 1 | 4 | 0 |
| LPKF LASER & ELECTRONICS SE | 3 | 1 | 1 |
| Merck KGaA | 3 | 14 | 2 |
| MorphoSys AG * | 6 | 3 | 0 |
| MTU Aero Engines AG | 0 | 10 | 0 |
| MUTARES AG | 2 | 0 | 0 |
| Münchener Rückversicherungs-Gesellschaft AG | 14 | 7 | 2 |
| NewWork SE | 0 | 3 | 0 |
| Nexus AG * | 0 | 1 | 0 |
| Nordex SE | 7 | 4 | 4 |
| NORMA GROUP SE | 2 | 6 | 2 |
| PATRIZIA SE | 10 | 13 | 2 |
| Porsche AG | 4 | 12 | 0 |
| Porsche Automobil Holding SE * | 5 | 6 | 4 |
| ProSiebenSat.1 Media SE | 12 | 6 | 3 |
| PVA TEPLA AG | 1 | 4 | 0 |
| QIAGEN NV | 4 | 9 | 6 |
| Rational AG | 3 | 4 | 0 |
| RENK Group AG | 5 | 10 | 0 |
| RTL Group SA | 0 | 5 | 0 |
| SALZGITTER AG | 5 | 3 | 1 |
| Sartorius AG * | 2 | 11 | 0 |
| SCHAEFFLER AG | 11 | 9 | 2 |
| SCHOTT Pharma AG & Co. KGaA | 2 | 6 | 0 |
| Scout24 SE | 14 | 6 | 0 |
| Siemens AG | 8 | 13 | 6 |
| Siemens Energy Global GmbH & Co. KG | 20 | 8 | 1 |
| Siemens Healthineers AG | 8 | 15 | 3 |
| Siltronic AG | 0 | 11 | 1 |
| SMA SOLAR TECHNOLOGY AG | 7 | 6 | 0 |
| SPRINGER NATURE AG & CO KGAA | 0 | 4 | 0 |
| SYNLAB AG * | 0 | 2 | 0 |
| TAG Immobilien AG | 5 | 10 | 0 |
| Talanx AG * | 7 | 8 | 10 |
| TeamViewer SE | 21 | 11 | 1 |
| ThyssenKrupp AG | 18 | 3 | 0 |
| United Internet AG | 5 | 6 | 1 |
| Verbio SE * | 1 | 1 | 1 |
| Volkswagen AG | 4 | 8 | 1 |
| Vonovia SE | 26 | 13 | 1 |
| Wacker Chemie AG | 0 | 4 | 0 |
| WUESTENROT & WUERTTEMBERGISCHE AG | 1 | 12 | 5 |

## Tranchenlauf ausgewertet und in den Master übernommen (Christian, 29.12.2026)

Lauf `wf_fa2378a9-67c`: 459 Firmenjahre (422 fertig, 35 teilweise, 2 nicht prüfbar: Airbus 2023
und Drägerwerk 2024, Bericht hinter Bot-Sperre). Der erste Durchgang endete am 28.12. mit 425
Firmenjahren am Nutzungslimit, die 34 übrigen (2024) liefen am 29.12. nach. Alle 1.385 LTI-Zeilen
des Masters haben ein Urteil. Auswertung (Skripte im Scratchpad `eval_tranchen.py`,
`build_tranche_apply.py`, `build_tranche_marks.py`) mit allen Listen in
`Review_Claude/tranchen_2026-12-28/auswertung/`, Prüfliste `Tranchen_Pruefliste_2026-12-29.xlsx`.

- 1.223 neue Zeilen vorgeschlagen. Zitat wörtlich gefunden bei 1.219 (11 davon nur als
  Tabellenwert auf der genannten Seite), 4 ohne prüfbares Zitat. 32 mögliche Dubletten nach Regel (c)
  (gleiche Kennzahl, gleicher Zielwert, gleiche Erreichung wie eine andere Zeile des Firmenjahrs).
  Beide Gruppen nur in der Prüfliste.
- Christians Entscheidungen (29.12.2026), alle wie empfohlen: alle 1.187 belegten Zeilen in den
  Master (575 Sicherheit hoch, 492 mittel, 120 niedrig), eigene Farbe hellrot, comments-Zusätze
  ohne Farbe anhängen, LTI-Vorschläge im Vorschlagsblatt mit Vermerk statt Löschen.
- Umgesetzt, jeweils mit Sicherung in `Rohdaten_final/_alt/` und Prüfung, dass alte Notizen und
  Farben bleiben: 2_8 hängt an 719 comments "Tranchenlauf 2026-12-29: ..." an (meist: gilt auch für
  Tranche X), 2_9 fügt 1.187 Zeilen ein (goal_id 3241 bis 4427, `coded_by` Claude, Master jetzt
  4.370 Zeilen), 2_10 markiert die neuen Zeilen hellrot (Tranche, Zeitraum, Beleg, Sicherheit in der
  Notiz an goal), 65 bestehende Zeilen rot (59 nicht im Jahr, 6 Dubletten), 6 unklare Zuordnungen und
  25 Werte außerhalb der Werteliste hellorange. Vorschlagsblatt: Spalte "Tranchenlauf 29.12.2026",
  587 LTI-Vorschläge als abgedeckt vermerkt.
- Darunter die am 23.12. eingefügte Zeile 3233 (Infineon 2025, Tranche 2021): laut Lauf endete die
  Tranche am 30.9.2024, gehört also nicht zu GJ 2025. Jetzt rot statt grün.
- Skripte: `config.py` neue Art `tranche_neu`. 2_10 behält frühere Markierungen (stärkere Farbe
  bleibt, Notizen werden ergänzt). 2_9 kopiert keine Füllfarbe der Ankerzeile mehr.
  Committet in ba313ff.

Aufteilung der Durchsicht (Christian, 29.12.2026): neue Spalte `final_review` (Heiko oder
Christian) am Ende von Ziele und im Vorschlagsblatt, geschrieben von `Codes/2_build/2_11_assign_review.py`
aus `Review_Claude/tranchen_2026-12-28/auswertung/Aufteilung_final_review_2026-12-29.csv`
(Scratchpad `split_review.py`). Je Firma eine Person (alle Jahre), selbst codierte Firmen prüft die
andere Person. Christian 91 Firmen (593 neue, 624 bestehende Zeilen, 162 Vorschläge), Heiko 87
Firmen (594, 625, 162). Sicherung `_alt/..._vor_2_11_2026-12-29_103107.xlsx`, Legende ergänzt.

Offen: Christian und Heiko gehen die Markierungen durch (Vorgehen in der Legende, Filter auf
`final_review`). Zeilen nicht
von Hand löschen, sondern "STREICHEN:" an den Anfang von comments schreiben, Claude löscht dann
mit 2_7. Danach Änderungen gegen die Sicherung protokollieren. Codebook 5.5 an Regel 0.2 (5)
anpassen.

Codebook im Repo (Christian, 29.12.2026): `claude/codebook/Codebook_EN.docx` (v1.0) und
`claude/codebook/Codebook_EN_v1.1.docx` (Entwurf vom 15.12.2026 mit nachverfolgten Änderungen)
sind Kopien der Dateien im Projektordner (byte-gleich, .gitignore dafür freigeschaltet). Vorher
geprüft: nur Regeln, keine lizenzierten Daten. Wird das Codebook geändert, die Kopie im Repo mit
ersetzen.

Codebook v1.1 nachgezogen (Christian, 29.12.2026): Die Entscheidungen vom 21., 23. und 28.12.2026
stehen jetzt als nachverfolgte Änderungen im Entwurf (Jahr = Ende des Geschäftsjahres, am selben
Tag umentschieden, siehe unten, Umweltquoten, `is_quantitative` nach bisheriger Praxis, Zu- und Abschläge, Mittelung über
Vorstände, `ESG_weight`/`weight_pct` ohne Auswertung, Tranchenregel). Einzelheiten und die offenen
Kommentare im Absatz zum Codebook-Entwurf in `PROJECT_PLAN.md`. Original im Projektordner und
Kopie im Repo ersetzt, alter Stand in `ESG-Financial Gap/_alt/`. Offen: Christian sieht die
Änderungen durch und nimmt sie an oder lehnt sie ab.

Leistungsjahr entschieden (Christian, 29.12.2026): `year` = Leistungsjahr des Ziels, wie im
Entwurf vom 15.12. vorgeschlagen (PROJECT_PLAN 0.2). Im Codebook stand die Regel schon als
nachverfolgte Änderung, nur die Kommentare 2 und 5 sind jetzt auf ENTSCHIEDEN gesetzt.

Jahresregel umentschieden (Christian, 29.12.2026): Ein abweichendes Geschäftsjahr gehört zum
Kalenderjahr, in dem es **beginnt** (GJ 2023/24 = 2023), wie in Codebook v1.0. Die Indexliste ist
die vom 2. Januar dieses Jahres und liegt damit immer vor dem Beginn des Geschäftsjahres. Das
ersetzt die Entscheidung vom 21.12. (Jahr des GJ-Endes). Codebook vom Stand 15.12. neu aufgebaut
(ohne die Änderungen zum GJ-Ende, ein Satz zur Indexliste neu), PROJECT_PLAN 0.2 (2) geändert.
Kennzahl ohne Zielwert entschieden (Christian, 29.12.2026): Eine Kennzahl ohne offengelegten
Zielwert ist qualitativ, es sei denn, Angaben im Bericht (z. B. eine Einheit) deuten darauf hin,
dass es intern einen Zielwert gibt, der nur nicht veröffentlicht wurde, etwa bei Kennzahlen, die
üblicherweise gemessen werden (z. B. "CO2-Emissionen senken"), dann quantitativ. Im Codebook bei
`is_quantitative` und in 5.3 eingetragen, ersetzt den v1.0-Satz "intern gesetzt, nicht offengelegt
= qualitativ" (PROJECT_PLAN 0.2 (1)). Offen: Ob der Master dieser Regel folgt, ist nicht geprüft.
Ein automatischer Abgleich geht nur eingeschränkt, weil `target_value` im Master (Stand 29.12.)
nur 2023 zu 16 %, 2024 zu 17 % und 2025 zu 46 % der Zeilen gefüllt ist.

Einzelziele, Teilziele, Modifikatoren und Kostenziele entschieden (Christian, 29.12.2026, Wortlaut
in PROJECT_PLAN 0.2 (4) und (9) bis (11)):
- Einzelziele: Jedes Einzelziel mit ESG- oder Finanzdefinition wird eine Zeile, auch wenn es nur
  für ein Vorstandsmitglied gilt. Mitglieder in `comments`, Erreichung bei mehreren nach (8).
- Teilziele: Verschiedene Kennzahlen werden je eine Zeile (z. B. CO2 Scope 1/2 und Scope 3).
  Dieselbe Kennzahl für mehrere Segmente (z. B. Umsatz je Segment) wird eine Zeile, Erreichung =
  Mittel gewichtet mit den Segmentgewichten aus dem Bericht, ohne Gewichte einfaches Mittel.
- Modifikatoren: Benannte ESG- oder Finanzkriterien werden je eine Zeile, Erreichung = der für das
  Jahr festgesetzte Faktor. Ermessensfaktoren ohne eigenes Ziel (z. B. Traton 2023) nicht.
- Kostenziele: Input (Kostengrenze in absoluter Höhe oder Budgeteinhaltung). Kennzahlen, die Kosten
  mit Erträgen verrechnen, bleiben Outcome. Rund 13 Zeilen laut Stichwortsuche vom 15.12.
Codebook vom Stand 15.12. neu aufgebaut: Satz in Abschnitt 1, drei Absätze in Abschnitt 3, 5.2
und `goal_category` auf Input, Punkt in 5.4, Kommentare 8 und 15. 67 nachverfolgte Änderungen,
17 Kommentare, Validator bestanden, Ablehnen aller Änderungen ergibt v1.0, in Word geöffnet.
Sicherung davor: `_alt/Codebook_EN_v1.1_vor_STI-Regeln_2026-12-29.docx`. Aus 0.2 ist im Codebook
nichts mehr offen.

Folgen für den Master (erst nach der Zusammenführung der Durchsicht, sonst Konflikt mit den Kopien
von Christian und Heiko):
- Firmen mit abweichendem Geschäftsjahr feststellen (steht nicht im Master) und für jede prüfen,
  nach welcher Regel ihre Jahre eingetragen sind. Am 21.12. war METRO 2025 = GJ 2024/25 (GJ-Ende),
  Heiko hatte Verbio "VB25" dem Jahr 2024 zugeordnet.
- Nach dem GJ-Ende eingetragene Firmenjahre um ein Jahr verschieben (`year` mit `2_8`),
  Stichprobe und `index` nach der Eikon-Liste des neuen Jahres prüfen, Firmenjahre am Rand
  (neu oder entfallend) mit Christian klären.
- Prüfen, nach welcher Regel FY2024 (SSRN-Fassung) diese Firmen eingetragen hat.
- Kostenziele mit `2_8` auf Input umcodieren (Liste in PROJECT_PLAN 0.2, vorher je Zeile am
  Bericht prüfen, ob ein Betrag oder eine Quote gemeint ist, z. B. W&W Kosteneffizienz).
- Nachtlauf-Funde zu Einzelzielen, Teilzielen und Modifikatoren nach den neuen Regeln prüfen,
  angenommene mit `2_9` eintragen. Segment-Mittel, die bisher einfach gemittelt sind, auf das
  gewichtete Mittel prüfen, wenn der Bericht Segmentgewichte nennt.

## LTI-Tranchen präzisiert, Folgen für die 902 fehlenden Ziele (Christian, 28.12.2026)

Regel (Wortlaut in `PROJECT_PLAN.md`, 0.2 (5), Präzisierung vom 28.12.2026): Jede Tranche, deren
Laufzeit das Jahr enthält, gehört ins Firmenjahr, auch ohne Erreichung (dann n.a.), weil ihre Ziele
verfolgt wurden. Als Erreichung für das Jahr gelten Jahresscheiben und die Erreichung der im Jahr
ausgelaufenen Tranche über den ganzen Zeitraum. Gleiche Kennzahl, gleicher Zielwert (falls
berichtet) und gleiche Erreichung (auch beide n.a.) in mehreren Tranchen ergeben eine Zeile.
Achtung: Der Nachtlauf kannte nur die alte Fassung (gewährte plus ausgelaufene mit Erreichung).
Laufende Tranchen ohne Erreichung hat er nicht gesucht, seine Vorschläge sind dafür unvollständig.

Herkunft der 902 Funde "fehlendes Ziel" im Blatt "Fehlende Ziele (Vorschlag)" (Stichwortsuche,
ungefähr): 872 nicht gegengeprüft, 235 Firmenjahre (nur 2023 und 2025), Median 3 je Firmenjahr.

- 587 LTI: 311 ältere Tranche (265 mit Erreichung, 39 ohne), 235 gewährte Tranche (207 ohne
  Erreichung), 41 sonstige. Fast alle Firmenjahre haben schon LTI-Zeilen, es fehlt die jeweils
  andere Tranche. Nach der Regel bleiben alle Kandidaten, deren Tranche das Jahr enthält. Gleiche
  Ziele in mehreren Tranchen werden zusammengelegt (Zahl erst nach Prüfung bekannt).
- 307 STI: 106 Einzelziele einzelner Vorstände, 57 Teilziele eines Sammelziels, 44 Modifikatoren
  oder Zu- und Abschläge (alle drei sind Codebook-Fragen, noch offen), 100 sonstige.
- 37 Dubletten (gleiches Firmenjahr, gleicher Zielname), 8 Firmenjahre mit 10 oder mehr Funden.

Filter nach der Regel (Skript im Scratchpad `filter_tranches.py`, Liste
`Review_Claude/tranchen_2026-12-28/Tranchen_Kandidaten_2026-12-28.csv`): Von 587 LTI-Vorschlägen
liegt nach dem Text bei 7 das Jahr nicht in der Tranche, die Stichprobe zeigt aber Lesefehler
(Freenet LTIP 5, Deutz LTI 2019 bis 2022 mit Laufzeit bis Februar 2023). 4 sind Dubletten
untereinander, 18 gleichen vermutlich einer Master-Zeile. Bleiben rund 560 in 201 Firmenjahren,
330 mit Erreichung, 228 mit n.a. Ob sie "exakt dasselbe Ziel" wie eine andere Tranche sind, geht
nur am Bericht.

Einzelziele, Teilziele und Modifikatoren: am 29.12.2026 entschieden (PROJECT_PLAN 0.2 (9) bis
(11), im Codebook Abschnitt 3). Prüflauf für die
Tranchen (Vorschlag Claude): je Firmenjahr mit LTI alle Tranchen, deren Laufzeit das Jahr enthält,
am Bericht auflisten, mit dem Master abgleichen, Dubletten nach (c) zusammenlegen, fehlende Zeilen
mit Beleg vorschlagen. Weil der Nachtlauf laufende Tranchen ohne Erreichung nicht gesucht hat,
müssen alle Firmenjahre mit LTI geprüft werden (2023: 149, 2025: 152, 2024: 151, falls 2024
einbezogen wird), nicht nur die 201 mit Vorschlägen. Von Christian freigegeben für alle drei
Jahre mit Opus, gestartet am 28.12.2026: 459 Firmenjahre, ein Agent je Firmenjahr, Ordner
`Review_Claude/tranchen_2026-12-28/` (Anweisung, Eingaben, Argumente zum Fortsetzen). Danach:
Zitate maschinell prüfen, Liste für Christian, neue Zeilen über 2_9 (grün), Dubletten und Zeilen
außerhalb des Jahres als Markierung. In den Master kommt nichts ohne Christians Ja.

## 9 Komponenten nachgetragen, Nachtlauf-Funde im Master farbig markiert (Christian, 23.12.2026)

Prüfung der 9 Komponenten ohne ESG-Zeile (Empfehlungen von Christian angenommen):

- 6 Zellen geändert (`Rohdaten_final/Korrekturen_2026-12-23_Pruefung_9_Komponenten.csv`, 2_8):
  `is_ESG` Finanziell → ESG bei Bilfinger 2025 (2384 bis 2386) und Lufthansa 2025 (2408, 2409),
  dieselben Ziele sind 2023 und 2024 ESG. Encavis 2023: Vermerk in `comments` von 389 zum
  ESG-Bonus ohne genannte Ziele, keine eigene Zeile.
- 14 Zeilen eingefügt (`Einfuegungen_2026-12-23_Pruefung_9_Komponenten.csv`, 2_9, goal_id 3227 bis
  3240, `coded_by` Claude): Telekom 2025 LTI (4), Infineon 2025 LTI (3), Rational 2025 LTI (4),
  Sartorius 2025 LTI (2), ThyssenKrupp 2023 STI (Talentziel). Quelle mit URL und Seite in jeder Zeile.
- Nicht aufgenommen: Rational ConnectedCooking (strategisch, Codebook 5.1), Porsche SE 2025 LTI
  (Aufschub des Bonus, wie 2023 und 2024 nur STI-Zeilen, keine Doppelzählung).

Markierung (neues Skript `Codes/2_build/2_10_mark_review.py`, Farben in `config.py`
`REVIEW_FILLS`, Legende im Master ergänzt, Sicherung `_alt/..._vor_2_10_2026-12-23_100517.xlsx`,
Protokoll `Rohdaten_final/Markierungen_log.csv`). Eingabe aus
`Review_Claude/markierung_2026-12-23/` (aus den 3.303 Funden des Nachtlaufs v2):

| Farbe | Bedeutung | Zellen |
|---|---|---|
| Orange kräftig | Abweichung, hohe Sicherheit | 1.152 |
| Orange hell | Abweichung, mittlere oder niedrige Sicherheit | 1.065 |
| Rot (ganze Zeile) | Zeile laut Prüfung überzählig | 48 Zeilen |
| Grün (ganze Zeile) | heute von Claude eingefügt | 14 Zeilen |
| Blau | heute von Claude geändert | 6 |

- Jede markierte Zelle hat eine Notiz (Autor "Claude Prüfung") mit Vorschlag, Grund, Seite, Zitat
  und Bericht-URL. Gelb war im Master schon belegt (418 Zellen), daher andere Farben.
- Nicht markiert: 570 Funde nur zu Gewichtsspalten (0.2 (7)), 3 widerlegte, 22 heute erledigte oder
  abgelehnte, 1 schon übernommener.
- 911 Funde ohne Zelle im Master (902 fehlende Ziele) stehen im neuen Blatt "Fehlende Ziele
  (Vorschlag)" mit leeren Spalten Entscheidung und Kommentar.
- 78 Notizen zu `achievement_pct` tragen den Hinweis auf die Mittelungsregel 0.2 (8).
- goal_id 651 (`target_baseline_year`, `target_horizon_year`) wurde seit der Prüfung geändert, die
  Notiz sagt das.
- 8 Zellen hatten vorher eine Designfarbe (Gewichtsspalten von 2577 und 2589, rote Zeilen), die
  Notiz nennt sie.

Nächste Schritte:

1. Christian geht die Markierungen durch: übernehmen = Wert ändern, ablehnen = stehen lassen, in
   beiden Fällen die Farbe entfernen. Rote Zeilen nicht selbst löschen (Hyperlinks), nur in der
   Notiz oder in `comments` vermerken.
2. Danach vergleicht Claude den Master mit der Sicherung vom 23.12. und protokolliert jede
   Änderung (Korrekturen-Log). Angenommene fehlende Ziele werden mit 2_9 eingefügt, abgelehnte
   überzählige Zeilen nur mit Christians Ja über 2_7 gelöscht.

## `ESG_weight` wird nicht ausgewertet, Zielerreichung bei mehreren Vorständen (Christian, 23.12.2026)

Entscheidungen (Wortlaut in `PROJECT_PLAN.md`, Zeile 0.2, Punkte (7) und (8)):

- `ESG_weight` wird nicht ausgewertet. Der ESG-Anteil unterscheidet sich oft zwischen den
  Vorstandsmitgliedern, der Master sammelt aber die Ziele des ganzen Vorstands. Wird ein Gewicht je
  Ziel gebraucht, bekommt jedes Ziel 1 / Zahl der Ziele der Firma im Jahr.
- Die 1.005 Zellen vom 22.12. bleiben stehen (Belege in `Review_Claude/esg_weight_2026-12-22/`).
  Sie werden nicht vervollständigt, 2024 wird nicht angeglichen. Die offenen Fälle der Liste
  `lookup/ESG_weight_Bericht_2026-12-22.xlsx` und die Regel mit dem Vorsitzenden sind erledigt.
- `achievement_pct` bei mehreren Vorstandsmitgliedern (bisherige Praxis): einfacher Mittelwert über
  die Mitglieder, für die eine Erreichung genau dieses Ziels berichtet ist, ohne Gesamterreichungen,
  die auch andere Ziele enthalten.

Folgen:

- Durchsicht der Nachtlauf-Funde: Der Nachtlauf kannte die Mittelungsregel nicht. Nach
  Stichwortsuche erwähnen bis zu 41 Funde zu `achievement_pct` in 32 Firmenjahren einen Mittelwert
  oder den CEO (z. B. Deutsche Bank 2025, ELMOS 2023). Ein Teil betrifft Mittelwerte über Teilziele,
  nicht über Vorstände (z. B. Aixtron 2023, Dräger 2023, Commerzbank 2025). Funde, die einen
  Mittelwert über Vorstände durch den Wert eines Mitglieds ersetzen, werden abgelehnt.
- Paper (Plan 3.4): Der Abschnitt "ESG Target Weighting and Target Achievement" mit
  `tab_a_esg_weight` und die Sätze zu den Gewichten in Executive Summary, Diskussion und Schluss
  gehen für das Panel nicht mehr. Streichen oder nur für 2024 behalten, mit Christina und Heiko.
- Codebook v1.1: Mittelungsregel bei `achievement_pct` und Vermerk, dass `ESG_weight` und
  `weight_pct` nicht ausgewertet werden, zu den übrigen offenen Punkten (Jahresregel, 5.2, 5.3,
  LTI-Tranchen, Zu- und Abschläge).

Aus dem Nachschlagen bleibt für die Ziele selbst wichtig (vor dem Einfrieren prüfen, Blatt "Offen"
der Liste):

- 9 Komponenten, für die der Bericht einen ESG-Anteil nennt, der Master aber keine ESG-Zeile hat:
  Bilfinger 2025 STI, Lufthansa 2025 STI, Telekom 2025 LTI, Infineon 2025 LTI, Porsche SE 2025 LTI,
  Rational 2025 LTI, Sartorius 2025 LTI, Encavis 2023 LTI, ThyssenKrupp 2023 STI. Hier fehlen
  vermutlich ESG-Ziele. (Erledigt am 23.12.2026, siehe oben.)
- 150 Einträge zu LTI-Tranchen, die im Master keine Zeilen haben. Ob sie nach der Tranchen-Regel
  (0.2 (5)) dazugehören, ist offen.

## Nachtlauf, Nachprüfung und ESG-Anteil je Komponente (Christian, 22.12.2026)

Nachtlauf (Lauf `wf_60a42a42-23e`): Er ist nach 1,9 Stunden am 5-Stunden-Limit stehen geblieben.
Die Erstprüfung ist für 308 von 309 Firmenjahren fertig (Zalando 2025 fehlt), die Gegenprüfung erst
für 4. Fundliste: `Review_Claude/nachtlauf_2026-12-21/Nachtlauf_Ergebnis_2026-12-22_v2.xlsx`
(3.303 Funde, Spalten "Entscheidung Christian" und "Kommentar" für die Durchsicht). Die
Gegenprüfung wird mit demselben Skript fortgesetzt, danach wird die Liste neu gebaut.

Blockierte Berichte: Bayer 2023 und 2025, Schaeffler 2023, Sixt 2023 und Symrise 2023 sind aus dem
Web-Archiv nachgeladen (`Verguetungsberichte_Cache/claude_downloads_2026-12-22/`, Herkunft in
`sources.csv`) und nachgeprüft (72 Funde, 69 bestätigt, 3 widerlegt, schon in der v2-Liste). Von
Hand im Browser zu laden: Airbus 2025 (Archivkopie abgeschnitten), E.ON 2025, Stabilus 2025 und
SCHOTT Pharma 2025 (die HV-Einladungen verweisen nur auf die Firmenseite).

ESG-Anteil je Komponente (Entscheidung 0.2 (7)): `ESG_weight` für 2023 und 2025 wie 2024.
`weight_pct` wird nicht geprüft und nicht ausgewertet, die Gewichtsfunde der Liste sind damit
zurückgestellt. Mit `2_8` geschrieben: `Korrekturen_2026-12-22_ESG_weight_2023_2025.csv`, 490
Zellen in 189 sauberen Komponenten (Prüfung bestanden, Backup in `_alt/`). Nachzusehen waren 412
Komponenten in 271 Firmenjahren, Liste in
`Review_Claude/esg_weight_2026-12-22/ESG_weight_nachschlagen_2026-12-22.xlsx` (202 mit sauberen
Daten, aber einem Fund des Nachtlaufs, 210 mit unsauberen Gewichten).

Nachschlagen im Bericht (Lauf `wf_fcdc5d0b-c8d`, Opus, gestartet 22.12. nachmittags): 407
Komponenten in 266 Firmenjahren, ein Agent je Firmenjahr. Jeder Wert hat Rechnung, Seite und Zitat.
5 Komponenten von Nicht-Mitgliedern entfallen. Regeln in `PROJECT_PLAN.md` 0.2 (7), Anweisung und
Eingaben in `Review_Claude/esg_weight_2026-12-22/lookup/`. Ein Skript prüft, ob jedes Zitat in der
Berichtsdatei steht und jede `goal_id` genau einem Eintrag zugeordnet ist. Geschrieben wird nur,
was alle Prüfungen besteht. Teil 1 (erste 70 Firmenjahre) mit `2_8` geschrieben:
`Korrekturen_2026-12-22_ESG_weight_Bericht_teil1.csv`, 268 Zellen, 80 Komponenten vollständig
(Prüfung bestanden, Backup in `_alt/`). Liste mit allen Einträgen und den offenen Fällen:
`lookup/ESG_weight_Bericht_teil1_2026-12-22.xlsx`. Lauf fertig (266 Firmenjahre, keine Fehler,
44 Minuten, 21,3 Mio. Tokens). Teil 2 mit `2_8` geschrieben:
`Korrekturen_2026-12-22_ESG_weight_Bericht_teil2.csv`, 737 Zellen (Prüfung bestanden, Backup in
`_alt/`). Zusammen 272 von 407 Komponenten vollständig. Gesamtliste mit allen 574 Einträgen:
`lookup/ESG_weight_Bericht_2026-12-22.xlsx` (Blätter Werte, Offen, Korrekturen 2_8). Stand
`ESG_weight` danach: 2023 71 % der Zeilen (ESG-Zeilen 64 %), 2025 74 % (71 %), 2024 95 % (96 %).
Überholt am 23.12.2026, `ESG_weight` wird nicht ausgewertet (siehe oben). Bis dahin offen waren
Komponenten mit ESG als reinem Faktor, nicht bestimmbarem Anteil, Widerspruch zum Master
(z. B. Anteil 0, aber ESG-Zeile im Master) und im Master fehlende LTI-Tranchen. Beim Angleichen
von 2024 prüfen: Dort trägt eine ausgelaufene Tranche teils den Anteil der gewährten Tranche
(z. B. Airbus LTI 2024: 0,3 ohne ESG-Zeile).

## Entscheidungen, Korrekturen und KI-Pilot (Christian, 21.12.2026, abends)

Entscheidungen (Wortlaut in `PROJECT_PLAN.md`, Zeilen 0.1 und 0.2):

- Nicht-Mitglieder (I01) bleiben in der Masterdatei und werden in der Analyse ausgeschlossen.
- `is_quantitative` bleibt bisherige Praxis, Codebook 5.3 wird angepasst.
- `year` = Kalenderjahr, in dem das Geschäftsjahr endet (GJ 2023/24 = 2024). Am 29.12.2026
  umentschieden: Jahr des GJ-Beginns (GJ 2023/24 = 2023).
- Umweltquoten-Regel angenommen, betroffene Zeilen werden vorher am Bericht geprüft.
- LTI: gewährte Tranche immer, ausgelaufene zusätzlich, wenn ihre Erreichung berichtet wird.
- Zu- und Abschläge: `achievement_pct` = 1 + Zuschlag/Maximum.
- Offen für das Codebook v1.1: Jahresregel, 5.2, 5.3, LTI-Tranchen und Zu-/Abschläge nachziehen.

Mit `2_8` geschrieben (Prüfung bestanden, Backups in `_alt/`):

- `Korrekturen_2026-12-21_mechanisch_Namen_METRO.csv`, 564 Zellen. 0/1 und Text in den
  Jahresspalten geleert (W07, W03), METRO 2024 Erreichung als Anteil, Encavis 2025
  Delisting-Datum, eine Schreibweise je ISIN (Tabelle `Namen_je_ISIN_2026-12-21.csv`).
- `Korrekturen_2026-12-21_METRO_2024_Quelle_Gewichte.csv`, 12 Zellen. Quelle ist der
  Vergütungsbericht 2023/24 in der Einladung zur HV 2025 (PDF-Seiten 23, 25, 30). Gewichte 0,4 /
  0,4 / 0,2 (STI) und 0,6 / 0,4 (LTI-Tranche 2020/21). Die zwei strategischen Ziele wirken als
  Faktor 0,8 bis 1,2 und bleiben ohne Gewicht.
- `2_4` danach: 175 Fehler statt 207. Rest: 88 I01, Inhaltliches (DHL 2023 Gewicht, CTS Eventim
  2023, CECONOMY 2023 Basisjahr, Aixtron 2025 ohne goal_id, K03/K04, P01) für den Nachtlauf.
- Noch offen bei METRO 2024: `integration` der strategischen Ziele steht auf Additiv statt
  Faktoriell. Nach der LTI-Regel fehlen außerdem die ESG-Ziele CO2 und Lebensmittelabfälle der
  Tranche 2023/24 (je 10 %, Bericht S. 28).

KI-Erstprüfung, Pilot mit 5 Firmenjahren (Ergebnis in
`Review_Claude/pilot_2026-12-21/Pilot_Ergebnis_2026-12-21.xlsx`):

- Opus: beide vorher eingebauten Fehler gefunden. Von 53 Funden hat die Gegenprüfung 47 bestätigt,
  1 widerlegt und 5 als unklar markiert. Claudes Stichprobe am Berichtstext: 4 von 4 richtig.
- Kosten: etwa 210.000 Tokens je Firmenjahr. Hiwi-Firmenjahre (317) etwa 65 Mio., alle 498
  etwa 100 Mio.
- Vergleichslauf mit Sonnet an denselben 5 Firmenjahren (Ergebnis in
  `Review_Claude/pilot_2026-12-21/Vergleich_Opus_Sonnet_2026-12-21.xlsx`): Sonnet hat nur einen der
  beiden eingebauten Fehler gefunden und etwa 16 der 47 bestätigten Opus-Funde. Zweimal kam es nicht
  an den Bericht. Bei Pfeiffer hat es die Werte des falschen Vorstandsmitglieds gelesen, und seine
  Gegenprüfung hat diese 4 falschen Funde bestätigt. Entscheidung: Prüfläufe mit Opus.
- Nachtlauf gestartet am 21.12.2026 gegen 21 Uhr: Opus, 309 Hiwi-Firmenjahre (1.983 Zeilen, ohne
  Nicht-Mitglieder und Pilot-Firmenjahre), darunter 10 noch nicht erhobene Firmenjahre. Dateien in
  `Review_Claude/nachtlauf_2026-12-21/`. Danach eine Fundliste als Excel wie beim Pilot. Die
  übrigen 169 Firmenjahre (SSRN, Heiko, Christian) können in einem zweiten Lauf folgen.
- Die bestätigten Funde des Pilots werden nach Christians Durchsicht mit `2_8`/`2_9` übernommen.

## Heikos Blöcke zusammengeführt (Christian, 21.12.2026)

Heikos Datei `ESG_Ziele_Panel_2023-2025_Stand_2026-12-19.xlsx` (Hessenbox) liegt lokal in
`Rohdaten_final/_eingang/`, also außerhalb des Musters `Stand_*.xlsx`, damit die Skripte sie nicht
für die Masterdatei halten. Sie beruht auf dem Stand vom 15.12., 14:35 Uhr. Christians Änderungen
vom 17. und 18.12. fehlen darin, aber keine Zelle wurde von beiden geändert. Mit Christians
Freigabe per Skript übernommen in `ESG_Ziele_Panel_2023-2025_Stand_2026-12-15.xlsx.xlsx`:

- `2_8`: 519 Zellen in 37 Zeilen (`Rohdaten_final/Korrekturen_2026-12-21_Heiko_Bloecke.csv`).
  Darin auch Heikos 7 Korrekturen außerhalb seiner Blöcke: Schaeffler 2023 Unfallquote
  `goal_type` Sicherheit, Sartorius 2025 Zielwerte in million Euro, IONOS 2025 LTI `integration`
  Faktoriell.
- `2_9`: 7 neue Zeilen mit `goal_id` 3220 bis 3226 (Vitesco 2023: 3, Grand City 2024: 1,
  Verbio 2025: 3).
- `2_7`: 20 Zeilen gelöscht.
  - Heikos 4 rote Platzhalter (Vitesco 2024: 1, CompuGroup 2024: 3).
  - MorphoSys 2024, SYNLAB 2024, Nexus 2025: je eine Zeile "keine Ziele offengelegt" behalten
    (1837, 1919, 2954), die 14 übrigen gelöscht.
  - Nach der Regel im Paper (Abschnitt 3: strategische und individuelle Ziele ohne ESG- oder
    Finanzdefinition werden nicht erfasst) nicht übernommen: Vitesco 2024 "Geschäftsintegration
    nach Übernahme durch Schaeffler" (3170), CompuGroup 2024 "Individuelle Ziele" (3158) und die
    zwei Verbio-2025-Zeilen "Individuelle Ziele" (STI 40 %, LTI 20 %). Ihr Inhalt steht weiter
    in Heikos Datei in `_eingang/`.
- Angeglichen: "keine Ziele offengelegt" klein geschrieben, Seitenzahl aus `review` an die URL in
  `source` angehängt, `review` in Heikos Blöcken leer, CompuGroup 2024 heißt wie 2023 und 2025
  "CompuGroup Medical SE & Co. KGaA".
- Stand danach: 3.169 Zeilen, höchste `goal_id` 3226. Eine unabhängige Kontrolle hat bestätigt:
  Außerhalb von Heikos Blöcken haben sich nur die 7 freigegebenen Zellen geändert. `2_4`
  (`Pruefliste_2026-12-15_xlsx_geprueft_2026-12-21.xlsx`) findet in Heikos Blöcken keinen Fehler,
  nur Prüf- und Entscheidungshinweise.

### Fragen an Heiko (die Antworten trägt Claude danach mit `2_8` ein)

- **Covestro 2024:** EBITDA-Ziel 2,5 mit Einheit "million Euro", gemeint vermutlich Mrd. €?
  ROCE-Ziel 1 mit Einheit "million Euro"? STI CO2-Emissionen `achievement_pct` = 3, also 300 %
  (`2_4` W05)?
- **Vitesco 2024:**
  - Die Gewichte stehen in `ESG_weight` statt in `weight_pct`, auch bei der EBIT-Marge
    (Finanziell): 0,1667 je STI-Ziel, im LTI 0,7 und 0,3. Welche Werte gehören in `weight_pct`?
  - Nachhaltigkeitsscore (3172): `achievement_pct` 1,3, der Kommentar sagt "vollständig
    erreicht". Ist 1,0 richtig oder ist 1,3 der Auszahlungsfaktor der Tranche?
  - Die Ziele stammen aus dem Schaeffler-Vergütungsbericht 2024 (laut deinem Kommentar nach der
    Übernahme durch Schaeffler). Christian hat übernommene Firmen ohne eigenen Bericht als
    "keine Ziele offengelegt" eingetragen (z. B. Encavis 2024). Sollen wir Vitesco 2024 auch so
    behandeln?
  - Bei TSR und Nachhaltigkeitsscore (3171, 3172) fehlt die Seitenzahl.
  - "EBIT im Elektrifizierungsgeschäft" ist als ESG (E, Nachhaltige Produkte / Produktion)
    codiert. Bewusst so?
- **CompuGroup 2024:** Bei Umsatz und Bereinigtem EBITDA sind `achievement_pct` und
  `achievement_indicator` leer. Gibt es Werte, oder gehört n.a. hinein? Die STI-Gewichte ergeben
  jetzt nur 30 %. Ist der Rest der Anteil der individuellen Ziele? Dann vermerken wir das in
  `comments`, wie bei Telefónica.
- **Verbio 2024:** Als Grund steht in `comments` nur "Keine Ziele offengelegt". Laut alter Notiz
  in `review` beruhte die Vergütung 2023 auf einer Gewinnformel statt auf Zielen. Gilt das auch
  für 2024? Dann bitte das als Grund und die Seite in `source`.
- **Verbio, Jahreszuordnung:** Den Bericht "VB25" hast du 2024 zugeordnet und
  "Verguetungsbericht_2026" dem Jahr 2025. Welche Monate umfasst Verbios Geschäftsjahr? Das hängt
  an der offenen Jahresregel für abweichende Geschäftsjahre (siehe unten, Punkt 3).
- **MorphoSys 2024 und Nexus 2025:** In `source` steht nichts. Bitte eine URL mit Seite angeben,
  die den Grund belegt (z. B. die Übernahme).
- **Nexus 2025:** Der Vergütungsbericht ist noch nicht veröffentlicht. Warten wir wie bei
  BayWa 2024, oder frieren wir "keine Ziele offengelegt" ein? Das entscheiden Christian und Heiko
  gemeinsam.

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
  freie `goal_id` (derzeit höchste: 3226, Stand 21.12.2026). Vorsicht beim Herunterziehen in Excel: Excel zählt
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
