#!/usr/bin/env python3
"""Gate K2: Belegart je Typ aus den Logs von A4 neu zaehlen (liest nur Logs)."""
import re, glob
def lies(muster):
    d = {}
    for f in glob.glob(muster):
        for l in open(f):
            m = re.match(r'^(\d+),(\d+),(\d+),(\d+) .*(KEINE|ZEIT|GEFUNDEN)', l)
            if m: d[tuple(map(int, m.groups()[:4]))] = m.group(5)
    return d
typen = [tuple(map(int, re.split('[-,]', l.strip()))) for l in open('runs/kern3_folge/a4_typen_alle.txt') if l.strip()]
g = lies('runs/kern3_folge/a4_gate_b*_zusammen.log.txt'); d = lies('runs/kern3_folge/a4_dfs_b*_zusammen.log.txt')
print('Typen in a4_typen_alle:', len(typen), 'verschieden:', len(set(typen)), '| gate-Eintraege', len(g), 'dfs-Eintraege', len(d))
print('gefunden irgendwo:', [t for t in typen if 'GEFUNDEN' in (g.get(t), d.get(t))])
zwei = [t for t in typen if g.get(t) == d.get(t) == 'KEINE']
nur_g = [t for t in typen if g.get(t) == 'KEINE' and d.get(t) != 'KEINE']
nur_d = [t for t in typen if d.get(t) == 'KEINE' and g.get(t) != 'KEINE']
offen = [t for t in typen if 'KEINE' not in (g.get(t), d.get(t))]
print('zwei Programme', len(zwei), zwei); print('nur kern3_gate', len(nur_g)); print('nur dfs', len(nur_d), nur_d); print('offen', len(offen), offen)
