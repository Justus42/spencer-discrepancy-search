# LANDKARTE

Stand 26.11.2026 abends (nach Auftrag V, Verdopplungszellen, kein neuer Wert; davor Auftrag K, Kern der Dimension 3, kein neuer Wert; davor Auftrag F, freie Suche bei d = 9, kein Treffer, kein neuer Wert; davor Auftrag C, Gegenrechnung der Ideenrunde, neue Zeilen zu Hadamard, Konferenzmatrizen und Zirkulanten, kein neuer Bestwert; davor Auftrag D, Leiter bei d = 10, kein Treffer, kein neuer Wert; davor Auftrag M, Mischform bei (18,5), kein neuer Tabellenwert; davor Auftrag LZ, Lean-Zertifikat für K(18,5) ≤ 50, kein neuer Tabellenwert; davor Auftrag B2, zweite Rechnung zu den 48ern unter P, und Auftrag N, Leiter in den Nachbarzellen; davor Auftrag E, Evolutionsschleife, Auftrag H, Zerlegung der Kern-⟨1,a⟩-Familie, Auftrag P, Gegenrechnung der Ideensammlung, Auftrag R9, Rang 9 bei (15,4), Auftrag G, Gruppenmatrizen, und Auftrag S, Suche im affinen Spann). Bester Quotient disc / √N je Matrixfamilie (Zeile) und Größe N (Spalte), N = max(n, Zeilen).
Ziel: Quotient > 5/√8 = 1,7678 (Rekord: Hamming + Nullspalte, N = 8). Für d gilt die Parität nicht in der Schwellenzeile;
bei ±1-Zeilen mit gerader Länge sind nur gerade d möglich.

**Belegart:** `e` exakt (vollständige Aufzählung, Werte aus `controls/`, `runs/teilA/`, `runs/teilC/`; Rekord-nahe Einträge
mit beiden Prüfskripten), `r` exakt über die Reduktion (Überdeckungsradius per Brute-Force, `construct_32.py`),
`g` obere Schranke: für jeden Fall ein Gegenbeispiel gefunden und nachgerechnet (exakter Wert nicht bekannt),
`s` Suche erfolglos: Quotient in Klammern ist das Ziel, das nicht erreicht wurde (kein Beweis, dass es nicht existiert).
`g*` wie `g`, aber die Gegenbeispiele wurden nur gefunden (Sieb), nicht gespeichert und nicht getrennt nachgerechnet.
Bei Familien mit mehreren Mitgliedern gilt der beste Wert; bei Teil C ist das Maximum über alle Klassen exakt
(jede Klasse durch ein Gegenbeispiel nach oben beschränkt, der beste Vertreter exakt). Ebenso bei den „Rundlauf“-Zeilen (Ansatz 3): jede Matrix der Familie per nachgerechnetem Gegenbeispiel nach oben beschränkt, mindestens eine exakt auf dem Wert; 0 Überlebende.

## N bis 20

| Familie | 6 | 7 | 8 | 9 | 10 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Rekordschwelle: d nötig (Quotient)** | 5 (2,041) | 5 (1,890) | 6 (2,121) | 6 (2,000) | 6 (1,897) | 7 (1,871) | 7 (1,807) | 8 (2,000) | 8 (1,940) | 8 (1,886) | 8 (1,835) | 8 (1,789) |
| Hamming [7,4] + Nullspalte (`ctrl_8`) |  |  | 1,768 e |  |  |  | |  |  |  |  |  |
| eigene Suche (`ctrl_9`) |  |  |  | 1,667 e |  |  | |  |  |  |  |  |
| 32-Wörter-Codes (`ctrl_16`, `ctrl_17`, `L2026_17x17`, `construct_32.py`) |  |  |  |  |  |  | | 1,750 e | 1,698 e |  | 1,606 e |  |
| Hadamard voll (Ordnung 20: 3 Klassen, 24: 60 Klassen, je mit Transponierten) |  |  |  |  |  |  | |  |  |  |  | 1,342 e |
| Hadamard ohne 1 Spalte (alle Spalten, alle Klassen) |  |  |  |  |  |  | |  |  |  |  | 1,565 e |
| Hadamard 20 ohne 2 / 24 ohne 3 Spalten (alle Paare/Tripel) |  |  |  |  |  |  | |  |  |  |  | 1,342 e |
| Hadamard ohne c Spalten, alle Spaltenmengen, c ≤ 4 (Ideenrunde 26.11., voll, zwei Programme: Orchestrator, Sitzung): Sylvester 8, 16, Klasse von `ctrl_16` mit Transponierter, Ordnung 20; dazu Paley 12 (Spalte fehlt): bestes d 5, 1,443 e |  |  | 1,768 e |  |  |  |  | 1,750 e |  |  |  | 1,565 e |
| Hadamard 20 mit einer oder zwei beliebig ersetzten Spalten (auch reell; 120 Fälle / 1140 Paare; disc 8 ausgeschlossen, voll, zwei Programme) |  |  |  |  |  |  |  |  |  |  |  | – (voll) |
| zirkulant 15 (alle 2^14 ersten Zeilen, Ideenrunde 26.11., voll, zwei Programme) |  |  |  |  |  |  | 1,291 e |  |  |  |  |  |
| Bahnen unter 5er-Zyklen plus Komplement (n=15: 40 Wörter, alle 525 Vierermengen, `bahn15_40w`) |  |  |  |  |  |  | |  |  |  |  | 1,565 e |
| Bahnen unter der 3-Sylowgruppe P des 48ers (n=20, R=6; 40 Wörter = Rekord 1,789 ausgeschlossen, voll, zwei Programme) | | | | | | | | | | | | – (voll) |
| (15,4) unter Spaltensymmetrie Primzahlordnung 7 (7+7+1), 11, 13: 30 Wörter ausgeschlossen, 32 Wörter nur Ordnung 7 (112 Lösungen, 2 Klassen, eine `ctrl_16`; voll) | | | | | | | | 1,750 e | | | | |
| Zwei-Bahnen-Codes (⟨g⟩ verschiebt zwei Blöcke der Länge q, f Fixspalten; Auftrag Z, voll): (15,4) 7+7+1 und (17,5) 7+7+3 je 32 Wörter, (20,6) mit 40 Wörtern in 10+10 und 9+9+2 (1 oder 2 volle Bahnen, Teilfälle s. u.) ausgeschlossen | | | | | | | | 1,750 e | 1,698 r | | | – (voll) |
| Paley-Konferenzmatrizen | 1,225 e |  |  |  | 0,949 e | 1,336 e | |  |  | 1,179 e |  |  |
| zirkulant n x n (Teil C, alle Klassen) |  | 1,134 e |  |  |  |  | |  |  | 0,943 e |  | 1,342 e |
| zirkulant + Einser-Zeile + Nullspalte, (n+1) x (n+1) (Teil C) |  |  | 1,768 e |  |  |  | |  |  |  | 0,918 e |  |
| Gruppenmatrizen nichtzyklisch n x n (Auftrag G, alle Klassen; 10 Gruppen der Ordnung 18, 20, 21, 25) |  |  |  |  |  |  |  |  |  | 0,943 e |  | 1,342 e |
| Gruppenmatrizen nichtzyklisch + Einser-Zeile + Nullspalte, (n+1) x (n+1) (Auftrag G, Ordnung 18 und 21) |  |  |  |  |  |  |  |  |  |  | 0,918 e |  |
| Gruppenmatrizen nichtzyklisch ohne 2 Spalten, n x (n-2) (Auftrag G) |  |  |  |  |  |  |  |  |  | ≤1,414 g |  | 1,342 e |
| Codes im affinen Spann bekannter Codes, (15,4) (Auftrag S): L(`ctrl_16`), L(2. Klasse), alle 254 Rang-9-Erweiterungen; Spalte 15 = 30 Wörter: Rang 8 und alle 9 Rang-9-Klassen (254 Erweiterungen) voll ausgeschlossen (Auftrag R9), Rang 10 nicht gerechnet |  |  |  |  |  |  | (1,807) s | 1,750 e |  |  |  |  |
| (15,4) mit 30 Wörtern nahe an einem 32er (Auftrag P): 13 Zeilen von `ctrl_16` oder `loesung111` gemeinsam, 2 Zeilen frei in [−1,1]^15 (alle 2 × 560 Tripel), 12 gemeinsam mit 3 freien (alle 2 × 1820); ganze Spalte neu gewählt (480 Fälle, immer 233 offen) | | | | | | | – (voll) | 1,750 e | | | | |
| kozyklische Matrizen n x n (Auftrag P): Gruppe E der Ordnung 2n mit zentraler Involution, f ungerade, alle f; n = 18: Z36, Dic9, Z3×Dic3; n = 20: Z40, Z5×Q8, Z5×D4, Z5×Z4×Z2, Dic10, D20 | | | | | | | | | | 1,414 e | | 1,342 e |
| Rundlauf Astra 2 Duaden (15x15, 59 049 Matrizen) | | | | | | | 0,775 e | | | | | |
| Rundlauf Sol 1 Fano-Ebenentausch (15x15, 153 664) | | | | | | | 1,291 e | | | | | |
| Rundlauf Astra 4 Walsh-Charts (20x20, 1 024) | | | | | | | | | | | | 0,894 e |
| Rundlauf Astra 6 Differenzblöcke (20x18, 2 160) | | | | | | | | | | | | 1,342 e |
| Rundlauf Sol 2 Paley-12-Verkabelung (20x20, 71 280) | | | | | | | | | | | | 0,894 e |
| Kern-⟨1,a⟩-Paare (U,W) bei (20,6), d = 8, abwechselnde Suche (Auftrag H): K = 10 (40 Wörter) in (11,9), (13,7), (10,10), (12,8) nicht erreicht | | | | | | | | | | | | (1,789) s |
| Kern ⟨1,a,b⟩, K Nebenklassen zu 8 Wörtern (Auftrag K): (16,4) K = 5 (40 Wörter, N = 20) in allen 55 Typen voll ausgeschlossen, bestes K = 8 (64 Wörter, N = 32, 1,414; Sylvester-Bauregel und Suche); K = 6 in 36 Typen voll ausgeschlossen, 19 offen; (18,5) K = 5 in 31 von 74 Typen voll ausgeschlossen, 43 offen (60 s), bestes K = 8 | | | | | | | | | | | | – (voll bei (16,4), zwei Programme); (1,789) s bei (18,5) |
| Kern ⟨1,a,b⟩ Folgeauftrag K2 (vorhandene Programme, kein neuer Suchcode): (18,5) K = 5 (40 Wörter, N = 20) in 67 von 74 Typen voll ausgeschlossen (6 Typen zwei Programme, 30 Typen ein Programm `kern3_gate`), 7 Typen offen; (18,5) K = 6 (48 Wörter) in 74 Typen mit `lsw` nicht erreicht, beste Restzahl 320 von 32 768; (20,6) K = 7, 6, 5 mit `lsw` in vier Typen nicht erreicht, beste Restzahl 48 / 250 / 926 von 131 072; K = 8 dort gefunden (Sylvester-Bauregel, 64 Wörter, N = 32) | | | | | | | | | | | | – (voll bei (18,5) K = 5 in 67 von 74 Typen); (1,789) s bei (18,5) 7 Typen, (20,6) |
| Freie Suche als Evolutionsschleife (Auftrag E), blind: (15,4) 16 Paare (32 Wörter) in 4 von 4 Läufen (Startwert 1: disc 7 dreifach); 15 Paare (30 Wörter, N = 15) nicht erreicht, beste Restzahl 233 offene Klassen |  |  |  |  |  |  | (1,807) s | 1,750 e |  |  |  |  |
| Verdopplungszellen (Auftrag V, p018 blind, Leiter von der Kontrolle abwärts): kleinste erreichte Paarzahl (19,6) 16, (17,5) 16, (22,7) 24, (24,8) 24 (bekannte Werte: 32 Wörter Tabelle, 48 Wörter eigener Wert); Ziele 10 / 10 / 12 / 12 Paare (20 x 20 und 20 x 18 disc 8, 24 x 23 und 24 x 25 disc 9; Quotienten 1,789, 1,789, 1,837, 1,800) nicht erreicht; beste Restzahl darunter: (19,6) 15 Paare 2236, (17,5) 15: 722, (22,7) 23: 616, (24,8) 22: 2064; am Ziel 26 192, 8952, ca. 234 600, ca. 733 000 offen | | | | | | | | | | | | (1,789) s |

## N ab 21

| Familie | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Rekordschwelle: d nötig (Quotient)** | 9 (1,964) | 9 (1,919) | 9 (1,877) | 9 (1,837) | 9 (1,800) | 10 (1,961) | 10 (1,925) | 10 (1,890) | 10 (1,857) | 10 (1,826) | 10 (1,796) | 11 (1,945) | 12 (1,897) |
| 32-Wörter-Codes (`ctrl_16`, `ctrl_17`, `L2026_17x17`, `construct_32.py`) | 1,528 r |  | 1,460 r |  |  |  |  |  |  |  |  |  |  |
| Hadamard voll (Ordnung 20: 3 Klassen, 24: 60 Klassen, je mit Transponierten) |  |  |  | 1,225 e |  |  |  |  |  |  |  |  |  |
| Hadamard ohne 1 Spalte (alle Spalten, alle Klassen) |  |  |  | 1,429 e |  |  |  |  |  |  |  |  |  |
| Hadamard 20 ohne 2 / 24 ohne 3 Spalten (alle Paare/Tripel) |  |  |  | 1,429 e |  |  |  |  |  |  |  |  |  |
| Hadamard ohne c Spalten (Ideenrunde 26.11., voll, zwei Programme): 24 alle 60 Klassen mit Transponierten, c ≤ 5 (d = 8 bei c = 2, 4); Paley II 28 voll; Sylvester 32 ohne 1 / 2 Spalten (9 / 8) |  |  |  | 1,633 e |  |  |  | 1,134 e |  |  |  | 1,591 e |  |
| Hadamard 24 ohne 1 / 3 / 5 Spalten plus eine freie ±1-Zeile, d = 9 (alle 2880 / 242 880 / 5 100 480 Fälle; c = 1 zwei Programme, c = 3, 5 nur Sitzung) |  |  |  |  | – (voll) |  |  |  |  |  |  |  |  |
| Paley-Konferenzmatrizen 26 und 30 (Ideenrunde 26.11., voll, zwei Programme) |  |  |  |  |  | 0,981 e |  |  |  | 1,278 e |  |  |  |
| Doppelung [[H,H],[H,-H]], H Hadamard 20, Bauregel 1+3/2+2 (40 x 36) |  |  |  |  |  |  |  |  |  |  |  |  | ≤1,265 g |
| Paley-12-Doppelung, Bauregel 1+3 und 2+2 (24 x 20) |  |  |  | 1,633 e |  |  |  |  |  |  |  |  |  |
| Überdeckungscodes aus Nebenklassen-Suche (48/52/56/60 Wörter bei (20,6), 52 bei (22,7), 64 bei (18,5); Auftrag N: 52/56/60 bei (18,5), 64 bei (21,6), (23,7), (25,8)) |  |  |  | 1,633 e |  | 1,569 e |  | 1,512 e |  | 1,461 e |  | 1,591 e |  |
| Bahnen unter der 3-Sylowgruppe P des 48ers (n=20, R=6; unter P 48 Wörter optimal, ≤ 46 ausgeschlossen, voll, zwei Programme) |  |  |  | 1,633 e |  |  |  |  |  |  |  |  |  |
| Zwei-Bahnen-Codes (Auftrag Z, 2 volle Bahnen + feste Paare): (25,8) q=11/12, (23,7) mit 50 Wörtern; (30,10), (28,9), (26,8) q=13/11 mit 62 Wörtern ausgeschlossen (voll) |  |  |  |  | – (voll) |  |  |  |  |  | – (voll) |  |  |
| Nebenklassen-Suche, nicht erreichte Ziele (N = 32, (21,6) mit 64 Wörtern, ist in Auftrag N erreicht, siehe oben) |  |  |  |  |  |  |  |  |  | (1,643) s |  |  |  |
| zirkulant n x n (Teil C, alle Klassen) | 1,091 e |  | 1,460 e | 1,225 e | 1,400 e | 1,177 e |  |  | 1,300 e | 1,095 e | 1,257 e |  |  |
| zirkulant + Einser-Zeile + Nullspalte, (n+1) x (n+1) (Teil C) | 1,309 e | 1,492 e |  | 1,429 e | 1,200 e | 1,373 e | 1,155 e |  |  |  |  |  |  |
| Gruppenmatrizen nichtzyklisch n x n (Auftrag G, alle Klassen; 10 Gruppen der Ordnung 18, 20, 21, 25) | 1,091 e |  |  |  | 1,400 e |  |  |  |  |  |  |  |  |
| Gruppenmatrizen nichtzyklisch + Einser-Zeile + Nullspalte, (n+1) x (n+1) (Auftrag G, Ordnung 18 und 21) |  | 1,492 e |  |  |  |  |  |  |  |  |  |  |  |
| Gruppenmatrizen nichtzyklisch ohne 2 Spalten, n x (n-2) (Auftrag G) | ≤1,527 g |  |  |  | 1,400 e |  |  |  |  |  |  |  |  |
| Codes im affinen Spann der 48er, (20,6) (Auftrag S): L(1p3), L(2p2), L(neunter 48er), lokale Suche; 23 Paare (46 Wörter, N = 23) nicht erreicht |  |  | (1,668) s | 1,633 e |  |  |  |  |  |  |  |  |  |
| kozyklische Matrizen n = 26 (Z52, Dic13), 28 (Z56, Z7×Q8, Z7×D4, Z7×Z4×Z2, Dic14, D28), 30 (Z60, Dic15) (Auftrag P, Sieb Ziel 10, alle f) | | | | | | ≤1,569 g* | | ≤1,512 g* | | ≤1,461 g* | | | |
| Rundlauf Astra 1 Paley-Scharnier (25x23, 4 356) | | | | | 1,400 e | | | | | | | | |
| Rundlauf Astra 3 Fano-Blöcke (25x21, 1 176) | | | | | 1,000 e | | | | | | | | |
| Rundlauf Astra 5 Golay-Bahnen (25x23, 2 346) | | | | | 1,400 e | | | | | | | | |
| Rundlauf Astra 7 SL(2,3) (25x25, 1 568) | | | | | 1,000 e | | | | | | | | |
| Rundlauf Astra 8 punktierte Walsh-Basen (31x30, 1 024) | | | | | | | | | | | 1,078 e | | |
| Rundlauf Sol 3 Walsh-Bänke (25x23, 8 192) | | | | | 1,000 e | | | | | | | | |
| Rundlauf Sol 4 Dreispalten-Lift (25x25, 7 920) | | | | | 1,400 e | | | | | | | | |
| Rundlauf Sol 5 Parabelbänder (25x25, 6 144) | | | | | 1,000 e | | | | | | | | |
| Rundlauf Sol 6 Paley-26 (31x26, 40 680) | | | | | | | | | | | 1,078 e | | |
| Rundlauf Sol 7 Hadamard-16 geschaltet (31x28, 17 920) | | | | | | | | | | | 0,718 e | | |
| Rundlauf Sol 8 vier Walsh-Bänke (31x30, 10 000) | | | | | | | | | | | 1,078 e | | |
| Kern-⟨1,a⟩-Paare (U,W) bei (20,6), d = 8 (Auftrag H): K = 12 aus Zufallsstart in (11,9) und (10,10); K = 11 (44 Wörter) in vier Typen nicht erreicht |  | (1,706) s |  | 1,633 e |  |  |  |  |  |  |  |  |  |
| Kern-⟨1,a⟩-Paare bei d = 9, K = 12 (48 Wörter), (21,6), (23,7), (25,8), sechs Typen (Auftrag H); U = Paley-12 ohne Spalte mit W 12 x 10 voll ausgeschlossen |  |  |  | (1,837) s | (1,800) s |  |  |  |  |  |  |  |  |
| Freie Suche als Evolutionsschleife (Auftrag E), (20,6): 24 Paare (48 Wörter) blind gefunden (1 von 4, disc 8 dreifach); 23 Paare (46 Wörter, N = 23) nicht erreicht, beste Restzahl 704 offene Klassen (fester Endpunkt) |  |  | (1,668) s | 1,633 e |  |  |  |  |  |  |  |  |  |
| Kern-⟨1,a⟩-Leiter in den Nachbarzellen mit dem Löser aus H (Auftrag N): (18,5) 52 (K = 13) / 56 / 60 Wörter, 48 nicht (Restzahl 1); (21,6), (23,7), (25,8) 64 Wörter erreicht, 60 nicht (3343 / 548 / 10 598); (16,4) 64 erreicht, 60 nicht (28); (19,5) 64 nicht (768) |  |  |  |  |  | 1,569 e |  | 1,512 e |  | 1,461 e; (1,643) s |  | 1,591 e |  |
| (18,5) mit 50 Wörtern: Zustand K = 12 mit Restzahl 1 aus Auftrag N plus eine freie Zeile (Gate N, Matrix 25 x 18, Rechnung des Orchestrators; in Lean bewiesen, Auftrag LZ) |  |  |  |  | 1,600 e |  |  |  |  |  |  |  |  |
| Mischform Nebenklassen plus freie Zeilen bei (18,5), d = 8 (Auftrag M, gemeinsame Suche `misch_alt`): (K, f) = (12, 1) 50 Wörter aus Zufallsstart 8 von 8 (disc 8 dreifach); 48 Wörter nicht erreicht: (11,2), (10,4), (9,6) bester Stand 4 offene Punkte (Typ (9,9)), laut Gate in allen 44 Läufen reine Paarzustände K = 12; 46 und 44 nicht begonnen |  |  |  | (1,633) s | 1,600 e |  |  |  |  |  |  |  |  |
| Kern-⟨1,a⟩-Leiter bei d = 10 mit dem Löser aus H (Auftrag D, K = 16 = 64 Wörter = N 32 mit Quotient 5/√8 = 1,768, kein Rekord; K = 15 = 60 Wörter = N 30, 1,826, nicht begonnen): Zellen (26,8), (28,9), (30,10), (24,7), (22,6), je 2–4 Typen, 4 Startwerte, 600 s ((30,10), (28,9): 1200 s) kein Treffer; beste Restzahl bei K = 16: (26,8) 115 136 (Typ (16,10); 8 weitere Startwerte 20 min: gleich), (28,9) 125 632 (Typ (15,13); 8 weitere Startwerte 30 min), (30,10) 1 911 391 (Typ (15,15), nur eine Runde in 1200 s), (24,7) 81 536 (Typ (16,8)), (22,6) 55 648 (Typ (13,9)); Kontrolle (25,8) d = 9 2 von 8 |  |  |  |  |  |  |  |  |  |  |  | (1,768) s |  |
| Freie Suche bei d = 9 (Auftrag F, p018 blind und p026 ab dem 64er aus N ohne schwächste Zeile): (25,8) 32 Paare (64 Wörter) blind nicht erreicht, beste Restzahl 5246; 31 Paare (62 Wörter, N = 31) nicht erreicht, 4727 (Start 6521); (23,7) 32 Paare blind 5539, 31 Paare 4072 (= Start, keine Verbesserung) |  |  |  |  |  |  |  |  |  |  | (1,616) s | (1,591) s |  |

## Bester Eintrag dieser Karte je N (nur `e`/`r`)

Nur die Familien oben, ohne Auffüllen. Jede Matrix der Größe N gibt mit Nullzeilen/-spalten auch d/√(N+k); so liegt z. B.
bei N = 18 schon `ctrl_17` mit 7/√18 = 1,650 über dem Tabellenwert.


| N | 6 | 7 | 8 | 9 | 10 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quotient | 1,225 | 1,134 | 1,768 | 1,667 | 0,949 | 1,336 | 1,291 | 1,750 | 1,698 | 1,414 | 1,606 | 1,565 | 1,528 | 1,492 | 1,460 | 1,633 | 1,600 | 1,569 | 1,155 | 1,512 | 1,300 | 1,461 | 1,257 | 1,591 |

## Zeilen mit einer Null, Einträge in {-1, 0, 1} (Auftrag A, 25.11.2026)

Eigene Tabelle, weil N = 11, 13 in den Tabellen oben fehlen. Protokoll `notes/laeufe/2026-11-25_einzelnull.md`.

| Familie | N | Ergebnis | Quotient | Belegart |
|---|---|---|---|---|
| n = 8, 8 Zeilen mit je einer Null (Träger 7) | 8 | 57 600 Lösungen mit disc 5, davon 55 680 mit verteilten Nullen (`runs/einzelnull/n8_verteilt.txt`) | 1,768 | e |
| n = 11, jede Zeile genau eine Null (Träger 10) | 11 | disc 6 ausgeschlossen; disc ist gerade, Zirkulant mit Nulldiagonale erreicht 4 | 1,206 (max.) | e |
| n = 11, Träger 10, 8, 6 gemischt | 11 | disc 6: Profile mit Budget ≤ 48 ausgeschlossen (voll); (3,0), (2,0), (1,1), (1,0), (0,1) offen | (1,809) | s |
| Zirkulant mit Nulldiagonale n = 11, 14, 17 (alle Klassen) | 11/14/17 | Maximum 4, 5, 6 | 1,206 / 1,336 / 1,455 | e |
| selbstkomplementäre Codes (13,3), Tabu-Leiter (n = 14 mit einer Null je Zeile ist äquivalent, P1) | 21 | kleinste erreichte Wortzahl **42** (21 x 13, disc 7, 3 Prüfprogramme); 40 nicht erreicht | 1,528 | e (42) / (1,565) s (40) |

## Zwei Halbzeilen bei n = 11

Zwei Zeilen mit je vier Hälften und sieben Einsen sowie neun Zeilen mit je einer Null und zehn Einsen, überall mit frei wählbaren Vorzeichen: Diskrepanz höchstens 5. Alle 287 Fälle bei Ziel 6 sind durch Ganzzahlzertifikate ausgeschlossen. [Lauf und Prüfung](notes/laeufe/2026-12-01_halbzeilen11.md).

Auch drei Halbzeilen plus acht Träger-10-Zeilen und drei Profile mit Träger 8 oder 6 haben Diskrepanz höchstens 5. [Profile und Fourier-Prüfung](notes/laeufe/2026-12-01_halbzeilen11_fourier.md).

## Nötige Dichte, Schranke für reelle Matrizen

Für reelle n x n-Matrizen in [-1,1] (auch mit Nullen aufgefüllte) mit disc > 5√(n/8) müssen 2n Kappen den Würfel {±1}^n überdecken; jede Kappe hat
Durchmesser ≤ D (D größte ganze Zahl mit 8(n−D)² > 25n). Mit dem Satz von Kleitman (J. Combin. Theory 1 (1966), 209–214; Zitat belegt, Volltext nicht eingesehen) fasst eine Kappe höchstens Kl Punkte.
Nötige Dichte 2n·Kl/2^n ≥ 1. Unter 1: Für dieses n schlägt keine reelle Matrix den Rekord (Belegart `e`, bedingt auf Kleitman). Dichte ≥ 1 sagt nichts.
Programm `src/dichte_schranke.py`, Protokoll `notes/laeufe/2026-11-24_reell16.md`.

| n | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D | 2 | 3 | 4 | 5 | 5 | 6 | 7 | 8 | 8 | 9 | 10 | 11 | 12 | 12 | 13 | 14 | 15 | 16 |
| nötige Dichte | **0,562** | **0,633** | 1,094 (ausgeschlossen, s. u.) | 1,203 | **0,785** | 1,200 | 1,292 | 1,777 | 1,229 | 1,306 | 1,733 | 1,829 | 2,306 | 1,645 | 1,724 | 2,142 | 2,235 | 2,694 |

Fett: unter 1, also n = 8, 9, 12 ausgeschlossen. Zusätzlich n = 10 (Dichte 1,094): nach Astras Argument, in Auftrag P (Teil 5) nachvollzogen und mit zwei Aufzählungen belegt, ohne Kleitman und ohne die Tabelle K(10,2) (`notes/laeufe/2026-11-25_pruef_ideen.md`). Lokal um `ctrl_16` / `ctrl_8` (Zeilen im L1-Abstand ≤ 2) gibt es ebenfalls nichts über 7 bzw. 5
(`notes/laeufe/2026-11-24_reell16.md`, Schritt 3).

## Einzelheiten zu den Zeilen

- **(15,4) unter Spaltensymmetrie:** Gegenrechnung 25.11.2026 (`notes/laeufe/2026-11-25_gegenrechnung15.md`, `src/gegen15_sym.py`, Logs `runs/gegenrechnung15/`):
  Ordnung 7 (7+7+1): 2 volle Bahnen + 2 feste Zeilen (32 Wörter) 112 Überdeckungen, bei 30 und 28 Wörtern 0 (kleinste Restzahl 466 bzw. 1100);
  Ordnung 13 (13+1+1) und 11 (11+1⁴): eine volle Bahn + 2–4 bzw. 4–6 feste Zeilen (30, 32, 34 Wörter) 0. Bestes Ergebnis 32 Wörter, disc 7, Quotient 1,750 (= `ctrl_16`).
- **Zwei-Bahnen-Codes (Auftrag Z, 25.11.2026):** Protokoll `notes/laeufe/2026-11-25_zweibahn.md`, Programm `src/zweibahn_zaehl.c`, Logs `runs/zweibahn/`.
  Kleinste erreichte Wortzahl je Zelle und Typ: (15,4) 7+7+1: 32 (112 Codes, 30 ausgeschlossen, alle Zusammensetzungen); (17,5) 7+7+3: 32
  (1792 Codes aus 2 vollen + 2 festen, mit ≤ 1 festem keiner). Keine Überdeckung innerhalb der Rekordgrenze: (20,6) 10+10 alle ≤ 20 Paare,
  10+10 2 volle + kurze ≤ 4, 9+9+2 2 volle + ≤ 2 und 1 volle + kurze ≤ 11; (25,8) 11+11+3 (2 volle + ≤ 3 fest, 1 volle + ≤ 14 fest),
  12+12+1 (2 volle + ≤ 1); (23,7) 11+11+1; (30,10) 13+13+4; (28,9) 13+13+2; (26,8) 13+13 und 11+11+4 (je 2 volle + feste).
  Bei allen Typen mit q = 9, 11 und 13 überdecken 2 volle Bahnen mit keiner Zahl fester Paare (bei q = 7 dagegen schon mit zwei). Für q = 11 und 13
  ist damit auch „1 volle Bahn + feste Paare“ ausgeschlossen, also jede Zusammensetzung innerhalb der Rekordgrenze. Nicht gezählt: kurze Bahnen > 1 bei q=12.
  Gate: `notes/gate_2026-11-25_zweibahn.md` (q = 11 mit zweitem Programm voll nachgezählt, q = 13 nur Stichprobe).
- **Hadamard, Ideenrunde 26.11.2026:** Zahlen aus `notes/ideen_2026-11-26.md` (3a, 3d, 3f), von Auftrag C mit eigenen Programmen gegengerechnet,
  keine Abweichung (`notes/laeufe/2026-11-26_gegenrechnung_ideen.md`, Logs `runs/gegenrechnung_ideen/`). Ordnung 24: disc 8 ohne 2 Spalten in 7420 von 33 120
  und ohne 4 Spalten in 42 304 von 1 275 120 Fällen (alle starr, Alleinanteil 1264 bis 1354); ohne 5 Spalten nie 9.
  Gate (`notes/gate_2026-11-26_gegenrechnung_ideen.md`): Trefferlisten fallweise gleich; die Fallzahlen zählen Originale und Transponierte, bis auf Äquivalenz sind es 3710 von 16 560 und 21 152 von 637 560.
- **32-Wörter-Codes:** N = 16, 17, 19 aus `controls/` (beide Prüfskripte, disc 7); N = 21, 23 nur Radius per Brute-Force (STATUS).
- **Hadamard:** volle Matrizen `controls/had20_klasse*.txt`, McKay-60 (`controls/had24_mckay_hex.txt`); ohne 1 Spalte:
  `runs/teilA/zusatz_ohne_eine_spalte.log.txt`; ohne 2/3 Spalten: `runs/teilA/a1*`, `a2*` (alle 1140 bzw. 242 880 Fälle).
- **Bahnen unter 5er-Zyklen plus Komplement:** `controls/bahn15_40w.txt` (20 x 15, beide Prüfskripte 7), Aufzählung vollständig
  (`notes/laeufe/2026-11-24_bahnen5.md`); bei n=20 nur 70 Wörter gefunden (60 Wörter: Suche erfolglos, 40: nicht versucht).
- **Bahnen unter der 3-Sylowgruppe P des 48ers:** P (Ordnung 9, nicht zyklisch, Normalteiler von Aut = 576) auf den 2^19 Zeilenpaaren,
  Bahnen 8/160/58 200. Vollständige Zählung: nur Bahnen der Größe 1/3 Minimum genau 24 Zeilen (19 008 Lösungen, 48er dabei); mit
  Neunerbahnen keine Überdeckung mit ≤ 23 Zeilen. Also kein P-invarianter Code mit 40, 42, 44 oder 46 Wörtern (Rekord bräuchte 40).
  Nur ein Element der Ordnung 3 (⟨g⟩, 174 848 Bahnen): Tabu-Kontrolle (48 Wörter) nicht bestanden (1 von 4 bzw. 0 von 4), < 48 ungeprüft.
  Protokoll `notes/laeufe/2026-11-25_bahnen3.md`.
- **Nebenklassen-Leiter unter 48 bei (20,6) (Auftrag L, 25.11.2026):** Kern ⟨1,a⟩, Typ (11,9). Kleinste erreichte Wortzahl weiter **48** (Quotient 1,633 e); der eine Treffer aus K=12-Zufallsstart (`runs/woerter_n20_R6_d2_K12_typ11-9_k12_seed5.txt`, disc 8 mit drei Programmen) ist kein neuer 48er, sondern zur Paley-Doppelung 1+3 gleichwertig (Gate: `notes/gate_2026-11-25_leiter48.md`). K=12 aus Zufallsstart: 1 von 16 Läufen à 1800 s (Kontrolle nicht bestanden), K=11 (44 Wörter, N = 22, 1,706) nicht versucht. Protokoll `notes/laeufe/2026-11-25_leiter48.md`.
- **Kern-⟨1,a⟩-Paare (U,W), Auftrag H (25.11.2026):** Protokoll `notes/laeufe/2026-11-25_zerlegung.md`, Suchcode `src/zerl_halb.c`, Prüfcode `src/zerl_offen.py`, Logs `runs/zerlegung/`.
  Kleinste erreichte Nebenklassenzahl je Typ und beste Restzahl darunter (offene Klassen (y,z)). d = 8, (20,6): (11,9) K = 12 (8 von 8 aus Zufallsstart, je ≤ 25 s, alle disc 8 mit drei Programmen), K = 11 Restzahl 1288, K = 10 3234;
  (10,10) K = 12 (1 Lauf, 39 s, disc 8), K = 11 1063, K = 10 1852; (12,8) K = 12 nicht erreicht (1 Lauf 300 s, Restzahl 180), K = 11 1836, K = 10 4280; (13,7) K = 12 nicht erreicht (300 s, 290), K = 11 2698, K = 10 5926.
  d = 9, K = 12 (keiner erreicht): (11,10) 12 957, (12,9) 11 002, (12,11) 1760, (13,10) 26 360, (12,13) 5280, (11,14) 5280. U = Paley-12 ohne Spalte: W 12 x 10 voll ausgeschlossen (Zählschranke), 12 x 12 und 12 x 14 unentschieden.
  Gate: `notes/gate_2026-11-25_zerlegung.md` (alle 89 gespeicherten Paare mit eigenem Zähler nachgezählt, die acht Kontrolltreffer mit drei Prüfprogrammen; die besten Zustände bei (12,11) und (12,13) liegen in einem bewiesen ausgeschlossenen Fall).
- **Leiter in den Nachbarzellen, Auftrag N (26.11.2026):** Protokoll `notes/laeufe/2026-11-25_leiter_nachbarzellen.md`, Treiber `src/run_leiter_*.sh` (Suchcode `src/zerl_halb.c` unverändert), Logs, Paare und Matrizen `runs/leiter_n/`.
  Kleinste erreichte Nebenklassenzahl K je Zelle und Typ (K Nebenklassen = 4K Wörter) und beste Restzahl darunter (4 Startwerte x 300 s je Stufe; im besten Typ je Zelle 12 Startwerte, davon 8 x 900 s):
  d = 8: (16,4): (8,8) 16 / 56, (9,7) 16 / 28 (12 Startwerte), (10,6) 16 / 82, (11,5) 16 / 78. (18,5): **(9,9) 13** / 1 (12 Startwerte), (10,8) 16 / 28, (11,7) 16 / 9, (12,6) 16 / 43.
  d = 9: (19,5): K = 16 in keinem Typ erreicht, Restzahl (10,9) 768 (12 Startwerte), (11,8) 1344, (12,7) 1344, (13,6) 1856. (21,6): (12,9) 16 / 3343 (nur 1 von 8 bei 900 s), (11,10) 1056, (13,8) 384, (14,7) 384 bei K = 16 nicht erreicht.
  (23,7): (12,11) 16 / 548 (fester Wert in 12 Startwerten), (13,10) 432, (14,9) 128, (15,8) 984 bei K = 16 nicht erreicht. (25,8): (16,9) 16 / 10 598, (13,12) 554, (14,11) 188, (15,10) 1168 bei K = 16 nicht erreicht.
  (20,6) d = 8, K = 11 (Schritt 4): (14,6) 4152, (15,5) 5996, (16,4) 9415, nicht erreicht. Matrizen mit drei Prüfprogrammen: (18,5) K = 13, 14, 15 (26/28/30 x 18, disc 8); K = 16 in (21,6), (23,7), (25,8) (32 x 21/23/25, disc 9). Alle 228 Restzahlen mit `zerl_offen.py` nachgezählt.
  Quotienten: (18,5) 52 Wörter N = 26 gleich dem bestehenden Wert 1,569; neu ist N = 32 mit 9/√32 = 1,591 (64 Wörter bei d = 9). Kein Rekordkandidat (Rekordweg: d = 8 mit K ≤ 10, d = 9 mit K ≤ 12). Belegart: Treffer exakt, Nichterreichtes Suche erfolglos.
  Gate: `notes/gate_2026-11-26_leiter_n.md` (alle 240 gespeicherten Paare nachgezählt; der 52er über alle 2^18 Punkte geprüft; aus den Zuständen mit Restzahl 1 im Gate ein Code mit 50 Wörtern gebaut, 25 x 18, disc 8 dreifach, N = 25 mit 8/√25 = 1,600).
- **Evolutionsschleife, Auftrag E (25.11.2026):** Protokoll `notes/laeufe/2026-11-25_evo.md`, Bewerter `src/evo_bewertung.c` (eingefroren), Programme
  `src/evo/p001.c`–`p025.c`, Archiv `runs/evo/archiv.tsv`. 29 Runden zu 4 Startwerten, 4,5 h. Kleinste erreichte Paarzahl: (15,4) 16 (blind, Runde 1),
  (20,6) 24 (blind, Doppelungsform, Runde 5). Beste Restzahl darunter: (15,4) 15 Paare 233; (20,6) 23 Paare **704** offene Klassen (Bonus g = 0,880 gegen
  1297 = 48er ohne Zeile; besser als 886 aus Auftrag S). Abbruch nach 10 Runden ohne Verbesserung; 22–20 Paare nicht begonnen. Belegart: Suche erfolglos.
  Gate: `notes/gate_2026-11-25_evo.md` (alle 116 Läufe des Archivs nachgezählt; Zusatzkontrolle: das Zielprogramm p018 findet bei 24 Paaren blind einen 48er, 2 von 2).
- **Gruppenmatrizen über nichtzyklischen Gruppen (Auftrag G, 25.11.2026):** Protokoll `notes/laeufe/2026-11-25_gruppen.md`, Programm `src/gruppenmatrix.c`
  (Prüfcode `src/gruppen_erzeuge.py`, `src/gruppen_pruef.py`), Tafeln und Logs `runs/gruppen/`, beste Matrizen `runs/gruppen/beste/` (beide Prüfskripte und `exakt_disc` gleich).
  A[g][h] = f(g^-1 h); alle Klassen bis auf Links-/Rechtsmultiplikation, Automorphismen und Komplement (nicht f(x^-1)). Kein Überlebender in keiner der zehn Gruppen
  (Z3xZ6, D9, S3xZ3, (Z3xZ3):Z2; Z2xZ10, D10, Dic5, F20; Z7:Z3; Z5xZ5). Größte Diskrepanz exakt: Ordnung 18: 4 (mit Rand N = 19: 4); Ordnung 20: 6;
  Z7:Z3: 5, mit Rand (N = 22) 7; Z5xZ5: 7. Zwei Spalten gestrichen (nur Klassen mit u >= d-2): Ordnung 20 exakt 6, Z5xZ5 exakt 7; bei Ordnung 18 und 21 ist die Menge leer,
  die Schranke u_max + 2 gibt höchstens 6 bzw. 7 (Zeichen `≤ … g`, nicht exakt bestimmt). Kein Wert liegt über dem zyklischen Wert gleicher Ordnung. Nicht gerechnet:
  Ordnung 24 (14 nichtzyklische Gruppen, Schwelle 10) und vier gestrichene Spalten bei Ordnung 25.
- **Gegenrechnung der Ideensammlung (Auftrag P, 25.11.2026):** Protokoll `notes/laeufe/2026-11-25_pruef_ideen.md`, Programme `src/pruef_ideen/`, getrennte Prüfer `verifiers/pruef_ideen/`, Belege `runs/pruef_ideen/`.
  (15,4): Für alle 560 Zeilentripel beider 32er-Klassen gibt es kein Paar Ersatzzeilen in [−1,1]^15 (Zertifikate aus 6–7 Lochklassen, Prüfer bestätigt); ebenso 4 gestrichen / 3 ersetzt (1820 Fälle je Klasse);
  ganze Spalte neu wählen bringt in allen 480 Fällen höchstens 233 offene Klassen, der Bestwert bleibt 1,750. Kozyklisch: n = 18 und 20 vollständig (exakter Bestwert disc 6, Gegenbeispiele gespeichert, `runs/pruef_ideen/kozyklisch/`),
  n = 26, 28, 30 nur als Sieb (disc ≤ 8). Die besten Matrizen (n = 18 aus Z36, Dic9, Z3×Dic3; n = 20 aus Z40, Z5×Q8, Dic10) melden alle drei Prüfprogramme als disc 6 (`runs/pruef_ideen/kozyklisch/beste/`). Zerlegungszahlen: `runs/pruef_ideen/zerlegung/`.
  Gate: `notes/gate_2026-11-25_pruef_ideen.md` (alle 4760 Zertifikate, alle 480 Spaltenfälle, alle Gegenbeispiele für n = 18 und 20 und der Zehn-Kugel-Fall mit eigenen Programmen nachgerechnet).
- **Codes im affinen Spann (Auftrag S, 25.11.2026):** Protokoll `notes/laeufe/2026-11-25_spann.md`, Programme `src/spann_*.{py,c}`, Logs `runs/spann/`.
  Kleinste erreichte Paarzahl je Zelle und Universum: (15,4): 16 Paare (32 Wörter) in L(`ctrl_16`), L(loesung111) und allen 9 Klassen von
  Rang-9-Erweiterungen; 15 Paare voll ausgeschlossen in L(`ctrl_16`) (Zählschranke), L(loesung111) (Tiefensuche mit und ohne Symmetrie),
  Rang 9: zuerst `ctrl_16` y=3 (42) und y=1 (14), loesung111 y=1 (7); die übrigen 6 Klassen (191 Erweiterungen: `ctrl_16` y=40 und y=7, loesung111 y=384, 128, 385, 129)
  in Auftrag R9 (25.11.2026, `notes/laeufe/2026-11-25_rang9.md`) in Aufgabenbereichen exakt entschieden: keine Lösung, zusammen 316 958 848 Knoten, 8181 s;
  Belegart voll, ein Programm, nur mit Symmetrie. Damit gibt es bei (15,4) keinen Code mit 30 Wörtern im affinen Spann einer der beiden bekannten 32er-Klassen bis Rang 9.
  (20,6): 24 Paare (48 Wörter) in L(1p3), L(2p2), L(neunter 48er); Kontrolle k=24 aus Zufallsstart 12 von 12; 23 Paare in 28 Läufen à 15 Min.
  nicht erreicht (beste Restzahl 886 Punktklassen). Rang 10 bei (15,4) und 78 weitere Universen bei (20,6) nicht gerechnet.
- **Doppelung Ordnung 40:** Test C in STATUS, alle 30 780 Spaltenauswahlen mit Gegenbeispiel max ≤ 8, Rekord bräuchte 12.
  Nur gleiche Zeilenausrichtung in beiden Hälften geprüft.
- **Paley-12-Doppelung:** `controls/had24_1p3_paley12.txt`, `had24_2p2_paley12.txt`, beide Prüfskripte disc 8.
- **Überdeckungscodes:** (20,6) mit 48/52/56/60 Wörtern gibt N = 24/26/28/30, (22,7) mit 52 Wörtern N = 26, (18,5) mit
  64 Wörtern N = 32, alle disc 8 mit beiden Prüfskripten. Nicht erreicht: (23,7) mit 60 Wörtern (N = 30, disc 9),
  (21,6) mit 64 Wörtern (N = 32, disc 9; in Auftrag N erreicht, siehe unten). Nicht gestartet: (25,8) mit 50 Wörtern (N = 25, disc 9, Quotient 1,800),
  (20,6) mit 40 Wörtern (N = 20, disc 8, Quotient 1,789).
- **Zirkulant (Teil C):** Protokoll `notes/laeufe/2026-11-24_zirkulant.md`, Matrizen `runs/teilC/beste/`.
  n = 7 ohne Rand ist Kontrolle (Maximum 3); mit Rand ist n = 7 der Hamming-Rekord (N = 8, disc 5).
- **Rundlauf (Ansatz 3):** 16 Familien aus je einem Python-Generator (`src/rundlauf/astra_*.py`, `sol_*.py`, Modellcode unverändert), 388 503 Matrizen, für jede ein Gegenbeispiel mit Maximum < d
  (d = Spalten − 2R: 7, 8, 9, 10), 0 Überlebende. Beste Familienwerte 3–7, Quotienten 0,718–1,400 gegen 1,7678. Protokoll `notes/laeufe/2026-11-24_rundlauf.md`, Gegenbeispiele `runs/rundlauf/*.txt.gz`.
  Die Beweise in den Modellantworten sind ungeprüft, der Auftragstext an die Modelle liegt nicht im Repo; die Quotienten gelten nur für die gelieferten Matrizen, nicht für die Zielzellen.
