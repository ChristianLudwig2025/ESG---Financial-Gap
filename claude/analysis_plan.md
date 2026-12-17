# Analyseplan: ESG-Financial Gap, Panel 2023-2025

Stand: 17.12.2026. Geschrieben vor dem Einfrieren des Datenstands (Projektplan 1.9). Nicht
öffentlich registriert. Zeitstempel ist der Git-Commit dieser Datei. Änderungen nach dem
Einfrieren kommen nur als datierter Eintrag in `claude/analysis_plan_deviations.md`, mit dem
Plan, der Entscheidung und dem Grund. Der ursprüngliche Text bleibt stehen.

| Abschnitt | Inhalt | Stand |
|---|---|---|
| A | Qualitative ESG-Ziele und Ermessen bei der Bewertung (Erweiterung von 2.3) | geschrieben 17.12.2026 |
| B | Hauptbefund je Jahr und innerhalb der Firma (2.1, 2.2) | folgt vor dem ersten Lauf auf dem eingefrorenen Stand |
| C | Design-Befunde (2.3), neue Beiträge 2.4 (a) bis (e), 2.5, Robustheit 2.6 | folgt |

## A. Qualitative ESG-Ziele und Ermessen bei der Bewertung

### A.1 Frage

Werden qualitative ESG-Ziele häufiger als erreicht gemeldet als quantitative ESG-Ziele
desselben Unternehmens im selben Jahr? Zeigt die gemeldete Erreichung qualitativer Ziele die
Spuren von Ermessen, also eine Häufung genau bei 100 % und eine geringere Streuung?

### A.2 Theorie und Vorhersagen

Der Rahmen hat zwei Stufen.

- **Zielsetzung (ex ante):** Nach der Goal-Setting-Theorie (Locke und Latham 1990) steigern
  konkrete und anspruchsvolle Ziele die Leistung. Die Theorie sagt, wie schwer ein Ziel
  gesetzt sein sollte. Wie streng es am Ende bewertet wird, sagt sie nicht.
- **Bewertung (ex post):** Bei qualitativen Zielen entscheidet der Aufsichtsrat nach Ablauf
  des Jahres, ob das Ziel erreicht ist. Die Literatur zur subjektiven Leistungsbewertung
  findet, dass mehr Ermessen mit milderen und stärker zusammengedrückten Bewertungen
  einhergeht (Moers 2005, Accounting, Organizations and Society 30(1), 67-80; Bol 2011,
  The Accounting Review). Beide sind noch nicht in `library.bib`.

Vorhersagen aus Stufe 2 für qualitative gegenüber quantitativen ESG-Zielen:

1. Sie werden häufiger als erreicht gemeldet (Milde).
2. Sie liegen häufiger genau bei 100 % (Häufung beim Ziel).
3. Sie weichen weniger von 100 % ab (Zusammendrücken).
4. Für die Höhe der Erreichung gibt es keine Vorhersage. Milde hebt sie, Zusammendrücken
   senkt sie.

Ein Unterschied zwischen Firmen ist kein Beleg für Ermessen bei der Zielart. Er kann auch
heißen, dass Firmen mit qualitativen Zielen überhaupt milder bewerten. Deshalb ist der
Vergleich innerhalb desselben Firmenjahres der Haupttest.

### A.3 Kenntnisstand beim Schreiben

Die Tests sind nicht blind. Folgende Ergebnisse waren beim Schreiben bekannt:

| Wann | Daten und Modell | Ergebnis (quantitativ gegenüber qualitativ, nur ESG-Ziele) |
|---|---|---|
| SSRN-Fassung | FY2024, 342 Ziele, Logit und OLS, Index- und Branchen-FE, Kontrollen | erreicht −0.257 (SE 0.356), Intensität 0.028 (SE 0.047), beide nicht signifikant |
| `9_2`, 30.10.2026 | Rohdaten vom 30.10., LPM | gepoolt mit Index-FE −10.7 Pp.\*\*, mit Firma×Jahr-FE −7.0 Pp. (n. s.), Intensität n. s. |
| 17.12.2026 | Arbeitsdatei `Stand_2026-12-15.xlsx.xlsx`, roh, ohne Kontrollen | erreicht 79.0 % gegenüber 89.8 % (603 und 290 Ziele), genau 100 %: 13.9 % gegenüber 25.9 %, SD 0.52 gegenüber 0.34, Mittel 1.18 gegenüber 1.15. Anteil erreicht je Jahr: 2023 80.2 / 96.6, 2024 78.3 / 82.7, 2025 78.8 / 92.0 |
| 17.12.2026 | `targets_panel.parquet` (aus `Stand_2026-12-15.xlsx`, `2_1` am 15.12.), LPM mit Firma×Jahr-FE, ohne Kontrollen | erreicht −8.6 Pp. (SE 6.1), Intensität −2.4 Pp. (SE 5.4). 891 Ziele, 132 Firmen, 94 Firmenjahre mit beiden Zielarten |

Der Plan legt deshalb Spezifikation und Lesart fest, bevor die endgültigen Zahlen vorliegen.
So kann später nicht zwischen Spezifikationen gewählt werden. Der Haupttest ist bewusst die
strengste Spezifikation, und gerade sie war in den Vorergebnissen nicht signifikant.

### A.4 Stichprobe

- Datengrundlage ist der eingefrorene Datenstand (1.9). Eine Beobachtung ist ein Ziel i der
  Firma f im Jahr t, mit `year` nach Entscheidung 0.2.
- In die Stichprobe kommen ESG-Ziele (`is_ESG` = "ESG") mit numerischem `achievement_pct`.
  Zeilen "keine Ziele offengelegt" fallen weg.
- `is_quantitative` gilt so, wie es im eingefrorenen Stand codiert ist. Ist die strenge
  Codebook-Regel (0.2) bis dahin nicht umgesetzt, wird sie als Robustheit R3 gerechnet.
- Kombinierte Domänen ("E,S,G" und ähnliche) bilden eine eigene Kategorie "kombiniert",
  damit keine Zeile wegfällt.
- Werte über 2.5 (die Plausibilitätsgrenze von `2_4`) sind vor dem Einfrieren geklärt. Der
  Haupttest wird nicht winsorisiert.
- Ziele ohne Erreichungswert fallen weg. Ob die Offenlegung selbst von der Zielart abhängt,
  prüft E3.
- Firmenkennung ist die ISIN.

### A.5 Ergebnisgrößen

| | Definition |
|---|---|
| Y1 erreicht | `achievement_indicator` × 100. Der Wert ist genau dann 1, wenn `achievement_pct` ≥ 1 (von `2_4` geprüft, Regel K01) |
| Y2 genau 100 % | 100, wenn \|`achievement_pct` − 1\| < 1e-9, sonst 0 |
| Y3 Abweichung | \|`achievement_pct` − 1\| × 100 |
| Y4 Intensität | `achievement_pct` × 100 |

### A.6 Gleichung (gleich für alle Ergebnisgrößen)

```
Y_ift = β Quant_ift + γ' Kategorie_ift + δ' Domäne_ift + λ LTI_ift + μ_ft + ε_ift
```

- Quant ist 1 für quantitative und 0 für qualitative Ziele.
- Kategorie umfasst Input und Output, Referenz ist Outcome. Domäne umfasst S, G und
  kombiniert, Referenz ist E. LTI ist 1 für Ziele im LTI.
- μ_ft sind Fixed Effects für Firma × Jahr. β wird damit nur aus Firmenjahren mit beiden
  Zielarten bestimmt, vorläufig 94.
- Geschätzt wird ein lineares Wahrscheinlichkeitsmodell bzw. OLS. Die Standardfehler sind
  nach Firma (ISIN) geclustert, mit `Codes/0_setup/estimation.py` (`correct_clusters`).
- Kategorie und Domäne sind Kontrollen, weil qualitative Ziele meist Input-, Output- und
  Governance-Ziele sind (SSRN-Anhang). Ohne diese Kontrollen misst β auch, wie nah ein Ziel
  am Handeln des Vorstands liegt, und nicht nur, ob es in Zahlen gemessen wird.

### A.7 Hypothesen und Tests

| | Ergebnisgröße | Vorhersage | Familie und Test |
|---|---|---|---|
| **H1** (primär) | Y1 erreicht | β < 0 | primär, α = 0.05, p-Wert zweiseitig |
| H2 (sekundär) | Y2 genau 100 % | β < 0 | sekundär, Holm-Korrektur über H2 und H3 |
| H3 (sekundär) | Y3 Abweichung | β > 0 | sekundär, Holm-Korrektur über H2 und H3 |
| E1 | Y4 Intensität | keine | explorativ |
| E2 | Stufung: qualitativ, quantitativ ohne Korridor, quantitativ mit Korridor (`has_corridor`) | Erreichung fällt über die Stufen | explorativ (Voraussetzung unten) |
| E3 | Offenlegung: 1, wenn `achievement_pct` vorhanden ist | keine | explorativ, Gleichung A.6 auf allen ESG-Zielen |
| E4 | H1 je Jahr, je E/S/G, je STI/LTI | keine | explorativ |
| E5 | Verteilung der Erreichung, qualitativ gegenüber quantitativ | Häufung bei 100 % | beschreibend, Abbildung |
| E6 | Y1, Zerlegung zwischen und innerhalb von Firmen (unten) | keine | explorativ, beschreibend |

- **Voraussetzung für E2:** `has_corridor` muss bereinigt sein. Am 17.12. waren 349 von 945
  quantitativen ESG-Zielen leer, die Werte gemischt (0, 0.0, 1.0, "Review"), und 59
  qualitative Ziele hatten Korridor = 1.
- **Explorative Ergebnisse:** Sie werden nicht korrigiert, nur beschreibend ausgewertet und
  im Paper als explorativ bezeichnet. Alle werden berichtet, auch Nullbefunde.

**E6 im Detail (ergänzt 17.12.2026).** E6 fragt, ob ein nicht signifikantes H1 an zu wenigen
Beobachtungen liegt oder daran, dass Firmen mit qualitativen Zielen allgemein milder
bewerten. Gerechnet werden drei Schätzer für β mit Y1. Alle kommen aus demselben Lauf auf dem
eingefrorenen Stand und haben dieselben Kontrollen wie A.6 (Kategorie, Domäne, LTI). Nur
Fixed Effects und Stichprobe unterscheiden sich:

| Schätzer | Fixed Effects | Stichprobe |
|---|---|---|
| β_a | Index × Jahr | alle ESG-Ziele aus A.4 |
| β_b | Index × Jahr | nur Firmenjahre mit qualitativen und quantitativen ESG-Zielen mit Erreichungswert |
| β_H1 | Firma × Jahr (= H1) | identifiziert aus denselben Firmenjahren wie β_b |

Berichtet werden alle drei mit 95-%-Konfidenzintervall. "Ähnlich" heißt: Der Unterschied ist
kleiner als die Hälfte von |β_a|.

Lesart:
- **β_b ähnlich β_a:** Die Firmenjahre mit beiden Zielarten sind nicht untypisch.
- **β_H1 ähnlich β_b:** Der Vergleich innerhalb desselben Firmenjahres nimmt den Unterschied
  nicht weg. Die Auswahl der Firmen erklärt ihn dann nicht. Ist H1 trotzdem nicht
  signifikant, liegt das an der Genauigkeit der Schätzung.
- **β_b ähnlich β_a, aber β_H1 nahe 0 (kleiner als die Hälfte von |β_b|):** Innerhalb
  derselben Firma gibt es keinen Unterschied. Der Unterschied zwischen Firmen spricht dann
  für allgemein mildere Bewertung in Firmen mit qualitativen Zielen, nicht für einen Effekt
  der Zielart.
- **β_b nicht ähnlich β_a:** Die Firmenjahre mit beiden Zielarten sind untypisch. H1 sagt
  dann wenig über die übrigen Firmen.

### A.8 Trennschärfe

- **Kleinster nachweisbarer Effekt:** Die Vorrechnung (letzte Zeile in A.3, ohne Kontrollen)
  ergibt für Y1 einen Standardfehler von 6.1 Pp. Bei 80 % Power und 5 % zweiseitig sind
  damit erst Effekte ab 2.8 × SE = 17 Pp. nachweisbar. Für Y4 liegt die Schwelle bei 15 Pp.
  Mit den Kontrollen wird sie eher größer.
- **Was zu erwarten ist:** Der Rohunterschied beträgt 11 Pp., der Punktschätzer innerhalb
  des Firmenjahres −8.6 Pp. Die noch offenen Firmenjahre (rund 100 Zeilen) ändern daran
  wenig. H1 wird deshalb eher nicht signifikant. Das steht hier vorab, damit ein Nullbefund
  nicht als "kein Effekt" gelesen wird.

### A.9 Lesart (vorab festgelegt)

- **H1 gestützt:** wenn β < 0 und p < 0.05. Unter der Ermessens-These wird ein Wert um
  −10 Pp. erwartet (Größe des Rohunterschieds), unter der Nullhypothese 0.
- **H1 nicht signifikant:** Bericht mit 95-%-Konfidenzintervall, als "innerhalb desselben
  Firmenjahres nicht nachweisbar". Außerdem wird gesagt, wie groß ein Effekt nach dem
  Konfidenzintervall höchstens sein kann. Die Aussage "kein Unterschied" ist nicht erlaubt.
- **Nur R1 signifikant (Vergleich zwischen Firmen):** Die Aussage beschränkt sich auf "Firmen
  mit qualitativen ESG-Zielen melden häufiger Erreichung". Das passt zu Ermessen, aber
  genauso zur Auswahl der Firmen.
- **"Consistent with discretion in evaluation":** Diese Formulierung steht im Paper nur, wenn
  H1 oder H2 (nach Holm) gestützt ist und V1 bestanden ist. Kausal wird nie formuliert.

### A.10 Prüfungen der Messung (vor dem Lesen der Ergebnisse)

- **V1, Codierung von "erfüllt":** 30 zufällig gezogene qualitative ESG-Ziele mit genau 1.0
  (fester Seed) werden gegen den Bericht geprüft. Die Frage ist, ob der Bericht 100 % bzw.
  den Faktor 1.0 nennt oder ob die codierende Person "Ziel erfüllt" in 1.0 übersetzt hat.
  Sind mehr als 6 von 30 übersetzt, misst Y2 unsere Konvention, und H2 wird als nicht
  auswertbar berichtet. Das Ergebnis von V1 wird festgehalten, bevor H2 gerechnet wird.
- **V2, wer codiert hat:** Der Rohunterschied liegt vor allem in 2023 und 2025, also in den
  neu erhobenen Jahren. R4 nimmt deshalb Fixed Effects für `coded_by` auf. Ändert sich β
  dadurch um mehr als die Hälfte, steht das im Paper.
- **V3, Doppelcodierung (1.7):** Kappa für `is_quantitative` und `achievement_indicator`
  wird berichtet.

### A.11 Robustheit (immer berichtet)

| | Änderung gegenüber A.6 |
|---|---|
| R1 | wie SSRN-Tabelle 3 Panel B: Logit (Y1) und OLS (Y4), Index×Jahr-FE, Branche (TRBC aus `2_3`), log Umsatz, Verschuldung (Eikon), Cluster Firma |
| R2 | Firmen-FE und Jahres-FE statt Firma×Jahr-FE |
| R3 | strenge `is_quantitative`-Regel (falls sie nicht schon im Haupttest gilt) |
| R4 | zusätzlich Fixed Effects für `coded_by` |
| R5 | ohne die Kontrollen für Kategorie, Domäne und LTI |
| R6 | ohne Ziele mit `integration` = Faktoriell oder Zu-/Abschlag (persönliche Faktoren, z. B. SGL) |
| R7 | bedingtes Logit mit Firma×Jahr-FE für Y1 |

### A.12 Bezug zum Hauptbefund

Der ESG-Abstand unter nur quantitativen Zielen gehört zu Abschnitt B (2.2). Vorläufig lag er
in `9_2` (Daten vom 30.10.) bei 22.5 Pp.\*\*\* mit Firma×Jahr-FE.

Für die Argumentation im Paper heißt das: Der Abstand entsteht schon bei der Zielsetzung
(Stufe 1). Qualitative Ziele kommen bei der Bewertung (Stufe 2) möglicherweise noch hinzu.

### A.13 Abweichungen

Noch keine.

Ergänzungen vor dem Einfrieren (keine Abweichungen, aber in Kenntnis der Zahlen in A.3):
- 17.12.2026: E6 (Zerlegung zwischen und innerhalb von Firmen) aufgenommen.
