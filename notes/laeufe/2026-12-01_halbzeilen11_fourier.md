# Vier weitere Profile bei n = 11

Die folgende Tabelle zählt Zeilen nach ihren Beträgen. Die Vorzeichen und die Positionen der Beträge sind frei. Eine Halbzeile enthält vier Hälften und sieben Einsen. Eine Zeile mit Träger 10, 8 beziehungsweise 6 enthält so viele Einsen und sonst Nullen.

| Träger 10 | Halbzeilen | Träger 8 | Träger 6 | Ergebnis |
| ---: | ---: | ---: | ---: | --- |
| 8 | 3 | 0 | 0 | Diskrepanz höchstens 5 |
| 8 | 2 | 0 | 1 | Diskrepanz höchstens 5 |
| 7 | 2 | 2 | 0 | Diskrepanz höchstens 5 |
| 7 | 1 | 3 | 0 | Diskrepanz höchstens 5 |

## Zählbedingung auf den Vorzeichenklassen

Für eine Zeile sei \(f(x)\) der Indikator für einen Treffer bei Schwelle 6 in der Vorzeichenklasse \(x \sim -x\). Für eine nichtleere gerade Koordinatenmenge \(S\) ist \(\chi_S(x)=\prod_{i\in S}x_i\) ein wohldefinierter Charakter mit Summe null. Schreibt man \(E=\sum_j |\{x:f_j(x)=1\}|-1024\), so muss bei einer vollständigen Überdeckung gelten

\[
\left|\sum_x \chi_S(x)\sum_j f_j(x)\right|\le E.
\]

Denn \(\sum_j f_j(x)-1\) ist dann nichtnegativ und hat Summe \(E\). Der Prüfer berechnet die dafür nötigen Koeffizienten direkt über alle 1.024 Vorzeichenklassen. Spaltenpermutationen verschieben die Koordinaten. Ein Vorzeichenwechsel einer Zeile in Koordinatenmenge \(T\) multipliziert ihren Koeffizienten mit \((-1)^{|S\cap T|}\).

| Betragstyp | Charakter mit 2 Koordinaten | Charakter mit 4 Koordinaten | Charakter mit 10 Koordinaten |
| --- | --- | --- | --- |
| Träger 10 | Betrag 40, null falls die Null enthalten ist | 0 | Betrag 72, falls genau die Null fehlt, sonst 0 |
| Halbzeile | positive Grundwerte 30, 16, 6 | Grundwerte 10, 4, 2, −4, −22 | positive Grundwerte 8, 14 |

Die Grundwerte der Halbzeile sind nach der Anzahl enthaltener Halbkoordinaten geordnet. Bei 10 Koordinaten sind es drei oder vier. Die Koeffizienten der Träger 8 und 6 verschwinden bei 10 Koordinaten.

## Drei Halbzeilen

Hier ist \(E=22\). Für jedes \(S\) mit 10 Koordinaten muss die Summe der Beiträge der Träger-10-Zeilen null sein. Andernfalls hätte sie Betrag mindestens 72, und drei Halbzeilen können zusammen höchstens 42 kompensieren. Deshalb kommt jede Nullposition in einer geraden Anzahl von Träger-10-Zeilen vor. Ein Charakter mit zwei Koordinaten erhält damit aus diesen Zeilen stets ein Vielfaches von 80.

Wie im [ersten Pilot](2026-12-01_halbzeilen11.md) ist die erste Halbzeile festgelegt. Für die zweite reichen 287 Vertreter. Beide weiteren Halbzeilen lassen sich mit gerader Anzahl von Minuszeichen orientieren. Beim Charakter, der Koordinate \(j\) auslässt, entspricht das Vorzeichen des Halbzeilenkoeffizienten dann dem Zeilenvorzeichen in \(j\). Die beiden weiteren Halbzeilen dürfen in keiner Koordinate beide positiv sein. Sonst hätten die drei Halbzeilen dort einen gemeinsamen Koeffizienten von mindestens 24. Nach dieser Bedingung werden alle 6.549.840 verbleibenden dritten Zeilen durchlaufen, einschließlich aller Anordnungen der vier Halbwerte. 42 bestehen die Bedingung für zwei Koordinaten. Keine besteht sie für vier Koordinaten.

## Drei gemischte Profile

Die beiden gemischten Profile mit zwei Halbzeilen haben \(E=4\). Orientiert man beide Halbzeilen mit gerader Minusanzahl, stimmen sie an mindestens einer Position im Vorzeichen überein. Vollständig entgegengesetzte Vorzeichen hätten in Länge 11 verschiedene Parität. Beim Charakter, der diese Position auslässt, haben ihre Beiträge zusammen Betrag zwischen 16 und 28. Dazu kommen Vielfache von 72 und Beiträge null der übrigen Zeilen. Der Abstand zu null beträgt mindestens 16.

Im Profil mit einer Halbzeile und drei Träger-8-Zeilen ist \(E=26\). Eine Halbzeile kann Beträge bis 14 kompensieren. Daher muss erneut jede Nullposition in einer geraden Anzahl von Träger-10-Zeilen vorkommen. Die Anzahl dieser Zeilen ist hier sieben.

## Nachrechnen

```sh
python3 verifiers/halbzeilen11/verify_spencer_11_fourier.py
```

Der Prüfer benötigt nur die Python-Standardbibliothek und die Zeilendarstellung aus dem ersten Pilot. Die drei gemischten Ausschlüsse folgen aus den Koeffizienten bei 10 Koordinaten.
