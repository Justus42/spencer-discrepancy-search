#!/usr/bin/env python3
"""Check all certificates for the two-half-row profile, using Python integers."""

from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path
import sys

N = 11
FULL = (1 << N) - 1
HALF = (1 << 4) - 1
POINTS = [x for x in range(FULL + 1) if x.bit_count() % 2 == 0]
WEIGHT = [x.bit_count() for x in range(FULL + 1)]


def require(condition):
    if not condition:
        raise ValueError("Invalid Spencer certificate")


def mask(positions):
    return sum(1 << j for j in positions)


def half_hits(positions, signs, x):
    # The row has been multiplied by two. Each sign error costs 4 or 2.
    error = x ^ signs
    return abs(18 - 4 * WEIGHT[error] + 2 * WEIGHT[error & positions]) >= 12


def standard_rows():
    for z in range(N):
        support = FULL ^ (1 << z)
        for signs in range(FULL + 1):
            if signs & ~support or signs > (signs ^ support):
                continue
            hits = [i for i, x in enumerate(POINTS)
                    if WEIGHT[(x ^ signs) & support] <= 2
                    or WEIGHT[(x ^ signs) & support] >= 8]
            require(len(hits) == 112)
            yield z, signs, hits


def second_rows():
    for overlap in range(5):
        widths = (overlap, 4 - overlap, 4 - overlap, 3 + overlap)
        blocks = []
        start = 0
        for width in widths:
            blocks.append(list(range(start, start + width)))
            start += width
        positions = mask(blocks[0] + blocks[2])
        for counts in product(*(range(width + 1) for width in widths)):
            if counts > tuple(w - c for w, c in zip(widths, counts)):
                continue
            signs = mask(j for b, c in zip(blocks, counts) for j in b[:c])
            cells = [part for b, c in zip(blocks, counts)
                     for part in (b[:c], b[c:]) if part]
            yield positions, signs, cells


def aggregate(rows, cells, covered):
    masks = [mask(cell) for cell in cells]
    point_keys = [tuple(WEIGHT[x & m] for m in reversed(masks)) for x in POINTS]
    counts = Counter(k for k, hit in zip(point_keys, covered) if not hit)
    require(all(k not in counts for k, hit in zip(point_keys, covered) if hit))
    keys = sorted(counts)
    indices = {k:i for i,k in enumerate(keys)}
    labels = [indices.get(k,-1) for k in point_keys]
    need = [counts[k] for k in keys]
    group = {j:i for i,cell in enumerate(cells) for j in cell}

    # Enumerate every standard row, then identify its orbit by the signs in
    # each cell. The sign of an entire row can be flipped.
    representatives = {}
    widths = list(map(len,cells))
    for z, signs, hits in rows:
        cell = group[z]
        digits = tuple(WEIGHT[signs & m] for m in masks)
        opposite = tuple(w - d - (cell == g)
                         for g, (w,d) in enumerate(zip(widths,digits)))
        representatives.setdefault((cell,min(digits,opposite)),hits)
    columns = []
    for key in sorted(representatives):
        column = [0] * len(need)
        for point in representatives[key]:
            k = labels[point]
            if k >= 0:
                column[k] += 1
        columns.append(column)
    return need, columns


def weighted_sums(dual, need, columns, allowed):
    require(all(0 <= p < len(need) and isinstance(w,int) and w >= 0
                for p,w in dual))
    covered = {j:sum(w * columns[j][p] for p,w in dual) for j in allowed}
    demand = sum(w * need[p] for p,w in dual)
    return demand, covered, max(covered.values(), default=0)


def verify_branch(cert, initial, columns):
    permitted = list(range(len(columns)))
    for step in cert["screen"]:
        goal, scores, best = weighted_sums(list(enumerate(step["dual"])),
                                           initial, columns, permitted)
        permitted = [j for j in permitted if goal <= 8 * best + scores[j]]
    columns = [columns[j] for j in permitted]
    tree = cert["nodes"]

    def visit(idx, demand, allowed, budget):
        require(0 <= idx < len(tree) and budget >= 0)
        kind, *data = tree[idx]
        if kind == "p":
            p, = data
            require(0 <= p < len(demand))
            require(demand[p] > budget * max((columns[j][p] for j in allowed), default=0))
        elif kind == "d":
            dual, = data
            goal, _, best = weighted_sums(dual,demand,columns,allowed)
            require(goal > budget * best)
        elif kind == "s":
            dual,p,children = data
            require(budget > 0 and 0 <= p < len(demand) and demand[p] > 0)
            goal,scores,best = weighted_sums(dual,demand,columns,allowed)
            allowed = [j for j in allowed if goal <= (budget-1) * best + scores[j]]
            if not children:
                require(demand[p] > budget * max((columns[j][p] for j in allowed), default=0))
                return
            choices = [j for j in allowed if columns[j][p]]
            require(sorted(j for j,_ in children) == choices)
            for column,child in children:
                require(0 <= child < idx)
                remaining = [b-a for a,b in zip(columns[column],demand)]
                visit(child,remaining,allowed,budget-1)
                # The earlier choices are excluded when a later choice is first.
                allowed.remove(column)
        else:
            raise ValueError("Unknown branch certificate rule")

    visit(cert["root"],initial,list(range(len(columns))),9)


def check(path):
    with gzip.open(path,"rt",encoding="utf-8") as file:
        data = json.load(file)
    cases = list(second_rows())
    require(data["version"] == 1 and len(cases) == len(data["cases"]) == 287)
    rows = list(standard_rows())
    require(len(rows) == 5_632 and len(POINTS) == 1_024)
    summary = Counter()
    for (positions,signs,cells),cert in zip(cases,data["cases"]):
        left = [half_hits(HALF,0,x) for x in POINTS]
        right = [half_hits(positions,signs,x) for x in POINTS]
        require(sum(left) == sum(right) == 50)
        covered = [a or b for a,b in zip(left,right)]
        kind = cert["kind"]
        need,columns = aggregate(rows,cells,covered)
        if kind == "weight":
            demand, _, best = weighted_sums(cert["dual"],need,columns,range(len(columns)))
            require(demand > 9 * best)
        elif kind == "branch":
            verify_branch(cert,need,columns)
        else:
            raise ValueError("Unknown certificate kind")
        summary[kind] += 1
    print("Verified 287 cases:", dict(sorted(summary.items())))


if __name__ == "__main__":
    default = Path(__file__).with_name("spencer_11_profile.json.gz")
    check(sys.argv[1] if len(sys.argv) > 1 else default)
