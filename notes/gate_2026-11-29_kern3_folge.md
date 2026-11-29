# Gate zu Auftrag K2 (Kern ⟨1,a,b⟩ bei (18,5) und (20,6)), 29.11.2026

Orchestrator-Gate. Sitzungsbranch `ccr-05f5d1c6-2a6jyz` (Commit `369b71a`, enthält `main` = `9703f34`; `main` seitdem unverändert).
Auftrag `notes/kern3_folge_2026-11-26_auftrag.md`, Protokoll `notes/laeufe/2026-11-26_kern3_folge.md`.
Beginn 06:46 UTC, Ende 06:59 UTC (Containeruhr, `date`; 07:46 bis 08:59 Uhr MEZ). Eigene Skripte und Logs: `notes/orchestrator/2026-11-29_gate_kern3_folge/`
(nur `zaehle_a4.py` ist neu; sonst `kern3_gate.c` und `pflanz.py` aus dem Gate zu Auftrag K). Eigene Rechenzeit etwa 11 Minuten auf 2 Kernen.

## Urteil: bestanden

Kein Treffer, kein Rekordkandidat, kein neuer Wert. Die Zahlen im Bericht stimmen bis auf eine Zählung im Protokoll (Punkt 1).
Bei (18,5) ist K = 5 (40 Wörter) jetzt in 67 von 74 Typen ausgeschlossen, 7 Typen sind offen. Bei (20,6) gibt es nur „Suche erfolglos“.

## Was ich selbst geprüft habe

| Aussage der Sitzung | eigene Prüfung | Ergebnis |
|---|---|---|
| Prüfdateien unberührt | `git diff` gegen `main` auf `verifiers/`, `src/check_disc.py`, `src/exakt_disc.c`, `src/kern3_such.c`, `kern3_gate.c`; `sha256sum -c verifiers/SHA256SUMS` | leer; 3 von 3 OK |
| Belegart je Typ bei A4 (43 Typen) | `zaehle_a4.py` liest beide Logsätze neu aus (`zaehle_a4.log.txt`) | 43 Typen, je ein Eintrag pro Programm; 6 zwei Programme, 30 nur `kern3_gate`, 0 nur `dfs`, 7 offen, nirgends GEFUNDEN; gleich wie Bericht |
| 67 von 74 | `runs/kern3/s4_K5_zusammen.log.txt`: 27 KEINE, 43 Zeitgrenze (70 Typen), dazu 4 per Faserbedingung | 27 + 4 + 36 = 67, offen 7; Summe 74 |
| `kern3_gate` KEINE reproduzierbar | drei der 30 Ein-Programm-Typen neu gerechnet, (10,5,2,1), (8,7,3,0), (7,7,4,0), je 300 s (`nach_*.log.txt`) | 3 von 3 KEINE mit exakt denselben Knotenzahlen (213 632, 228 336, 299 488) |
| Positivkontrolle der vollständigen Suche bei m = 18 (fehlte im Auftrag) | `pflanz.py` auf den vier `lsw`-Treffern K = 8 aus 0 c: Kern selbst bestimmt, drei Nebenklassen gestrichen, mit `kern3_gate` neu gesucht (`pflanz_18_5.log.txt`) | 4 von 4 GEFUNDEN, Ergänzung deckt 0 offen (0 bis 45 s). Mit vier gestrichenen: (7,4,4,3) GEFUNDEN in 10 s, die drei anderen in 120 s nicht entschieden (Zeitgrenze von außen) |
| B1-Treffer haben Diskrepanz 8 | `pruefe_matrix.py runs/kern3_folge/b1_K8lsw_5-5-5-5.matrix.txt --erwartet 8` (`pruefe_b1_5-5-5-5.log.txt`) | dreimal 8 |
| Messlatten und Abbruchregeln | Auftrag gegen Protokoll gelesen | A2 bestanden (alle vier unter „ohne zwei“), A3 gerechnet, `lsw` K = 5 richtig ausgelassen; B4 richtig ausgelassen |

## Widerspruch und Einschränkungen

1. **Zählfehler im Protokoll, Tabelle „Zahlen nach Belegart“.** Dort steht „31 (Auftrag K) + 6 = 37“ unter „voll, zwei Programme“ und zusätzlich 4 unter „Faser“.
   Die 31 aus Auftrag K enthalten die 4 Faser-Typen schon. Richtig: **33 zwei Programme, 4 Faser, 30 ein Programm, 7 offen** (Summe 74).
   `STATUS.md` und `LANDKARTE.md` hatten es richtig (67 von 74). Im Protokoll ist eine Berichtigungszeile ergänzt.
2. **Die 30 Ein-Programm-Ausschlüsse hängen an meinem eigenen Programm.** `kern3_gate.c` hat der Orchestrator geschrieben, nicht die Sitzung.
   Gestützt ist es durch Brute-Force an kleinen Zellen (65 von 65), die 31 Typen aus Auftrag K, 6 Typen hier, die Pflanzprobe bei m = 16 und jetzt bei m = 18
   und die exakte Reproduktion. Beide Programme benutzen aber dieselben zwei Zählschranken (Gate K, Punkt 5). Belegart bleibt „voll, ein Programm“.
3. **Die Abweichung in der Reihenfolge nehme ich an.** Am Ergebnis ändert sie nichts; beide Programme liefen auf allen 43 Typen je 300 s.
4. **Die sieben offenen Typen sind genau die ausgeglichenen mit dem größten |S|** (10 683 bis 11 558). Dort wäre eine Lösung am ehesten zu erwarten (Vermutung,
   unbelegt). Die Zählschranke schneidet nicht: 5·|S|/2^15 liegt bei 1,6 bis 1,76. Wie weit die Suchen dort gekommen sind, weiß ich nicht: `kern3_gate` meldet nur Knoten,
   und den Zähler `c2_fertig` von `dfs` kann ich ohne Lesen des Codes nicht als Anteil deuten.
5. **`lsw` ist bei verschiedenen Startwerten fast deterministisch.** In A2 enden Startwert 1 und 2 in allen vier Typen bei derselben Restzahl, mit anderen Vertretern
   (wohl dieselbe Lösung bis auf Symmetrie, nicht geprüft). Weitere Startwerte mit demselben Verfahren bringen vermutlich wenig.
6. **(20,6) ist nur angetastet.** Keine vollständige Suche möglich (`kern3_gate` kann m ≤ 18, `dfs` dort ungeprüft), und `lsw` bleibt bei K = 5 mindestens 926 Klassen entfernt.
   Für einen Rekord bei (20,6) in dieser Familie sehe ich mit dem vorhandenen Code keinen Weg.

## Folgen

- Die Familie Kern ⟨1,a,b⟩ ist bei (18,5) bis auf sieben Typen geschlossen. Ein Folgeauftrag K3 wäre ohne neuen Code möglich: nur `kern3_gate` auf den sieben Typen
  mit langer Zeitgrenze. Billiger erster Test: der kleinste offene Fall (7,4,4,3) 30 Minuten; entscheidet er nicht, abbrechen, denn eine Laufzeitschätzung fehlt (Punkt 4).
  Alternativ auf dem PC (8 Kerne) über Nacht, sieben Prozesse. Erfolgschance unkalibriert; ich erwarte eher einen vollständigen Ausschluss. Entscheidung bei Justus.
- (20,6) in dieser Familie ruhen lassen.
- `dfs` als Zweitprogramm für die 30 Ein-Programm-Typen nur, falls K3 einen Treffer oder einen vollständigen Ausschluss liefert und das gemeldet werden soll.

## Eingetragen

`STATUS.md`: Stand-Zeile; „Gate steht aus“ in Negativbefund und offenen Punkten durch das Gate ersetzt; Zählung „33 zwei Programme“ ergänzt; meine Pflanzprobe mit vier Streichungen
als Fehlversuch. Protokoll der Sitzung: eine Berichtigungszeile unter der Tabelle. `LANDKARTE.md` unverändert (die Zeile der Sitzung ist richtig).
