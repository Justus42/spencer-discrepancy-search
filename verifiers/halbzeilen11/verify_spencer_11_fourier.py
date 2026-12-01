#!/usr/bin/env python3
"""Check four further row profiles at discrepancy threshold 6."""

from itertools import combinations

from verify_spencer_11_profile import FULL, HALF, N, POINTS, half_hits, second_rows


def require(condition):
    if not condition:
        raise ValueError("Invalid Spencer Fourier exclusion")


def parity(mask):
    return -1 if mask.bit_count() % 2 else 1


def masks_of_size(size):
    return [sum(1 << j for j in indices) for indices in combinations(range(N), size)]


def coefficient(points, character):
    return sum(parity(point & character) for point in points)


def half_coefficient(table, support, signs, character):
    return parity(signs & character) * table[(support & character).bit_count()]


def integer_row_hits(support, point):
    return abs(support.bit_count() - 2 * (support & point).bit_count()) >= 6


def check_tables(characters, tables):
    standard_support = FULL ^ 1
    standard_hits = [point for point in POINTS if integer_row_hits(standard_support, point)]
    half_points = [point for point in POINTS if half_hits(HALF, 0, point)]
    require(len(standard_hits) == 112 and len(half_points) == 50)
    for size, base in ((2, 40), (4, 0), (10, 72)):
        for character in characters[size]:
            expected = 0 if character & 1 else base
            require(coefficient(standard_hits, character) == expected)
            require(coefficient(half_points, character) ==
                    half_coefficient(tables[size], HALF, 0, character))
    for support_size, volume in ((8, 72), (6, 32)):
        support = (1 << support_size) - 1
        hits = [point for point in POINTS if integer_row_hits(support, point)]
        require(len(hits) == volume)
        require(all(coefficient(hits, character) == 0 for character in characters[10]))


def odd_subsets(mask):
    subset = mask
    while subset:
        if subset.bit_count() % 2:
            yield subset
        subset = (subset - 1) & mask


def check_three_halves(characters, tables):
    positions = characters[4]
    all_positions = (1 << len(positions)) - 1
    pair_masks = characters[2]
    choices_by_pair = []
    for pair in pair_masks:
        choices = [0, 0, 0]
        for j, candidate in enumerate(positions):
            choices[(pair & candidate).bit_count()] |= 1 << j
        choices_by_pair.append(choices)

    volume_excess = 8 * 112 + 3 * 50 - len(POINTS)
    require(volume_excess == 22)
    allowed_table = {}
    for pair, choices in zip(pair_masks, choices_by_pair):
        for partial in range(-60, 61):
            for sign in (-1, 1):
                allowed = 0
                for coeff, mask in zip(tables[2], choices):
                    value = partial + sign * coeff
                    distance = min(value % 80, -value % 80)
                    if distance <= volume_excess:
                        allowed |= mask
                allowed_table[pair, partial, sign] = allowed

    passed_ten, passed_two, passed_four = 0, 0, 0
    cases = list(second_rows())
    require(len(cases) == 287)
    for second_support, second_signs, _ in cases:
        # Even orientation picks a unique sign mask for each signed row.
        if parity(second_signs) == -1:
            second_signs ^= FULL
        partial_pairs = [
            half_coefficient(tables[2], HALF, 0, pair)
            + half_coefficient(tables[2], second_support, second_signs, pair)
            for pair in pair_masks
        ]
        for third_positives in odd_subsets(second_signs):
            # Weight 10 forces the positive positions of the second and third
            # even orientations to be disjoint.
            third_signs = FULL ^ third_positives
            passed_ten += len(positions)
            options = all_positions
            for pair, partial in zip(pair_masks, partial_pairs):
                options &= allowed_table[pair, partial, parity(third_signs & pair)]
                if options == 0:
                    break
            passed_two += options.bit_count()
            while options:
                bit = options & -options
                options ^= bit
                third_support = positions[bit.bit_length() - 1]
                triple = ((HALF, 0), (second_support, second_signs), (third_support, third_signs))
                if all(
                    abs(sum(half_coefficient(tables[4], support, signs, character)
                            for support, signs in triple)) <= volume_excess
                    for character in positions
                ):
                    passed_four += 1
    require((passed_ten, passed_two, passed_four) == (6_549_840, 42, 0))
    print("Three half rows: 6,549,840 candidates at weight 10, 42 at weight 2, none at weight 4")


def check_two_small_slack_profiles():
    excesses = (8 * 112 + 2 * 50 + 32 - len(POINTS),
                7 * 112 + 2 * 50 + 2 * 72 - len(POINTS))
    # Two even sign masks in odd dimension agree in at least one position.
    # At the associated character of weight 10 their contributions have
    # the same sign and absolute values in {8, 14}. Every possible sum has
    # distance at least 16 from the standard rows' multiples of 72.
    distance = min(
        min((a + b) % 72, -(a + b) % 72)
        for a in (8, 14) for b in (8, 14)
    )
    require(excesses == (4, 4) and all(0 <= excess < distance for excess in excesses))
    print("Two mixed profiles with two half rows: excess 4, weight-10 lower bound 16")


def check_odd_standard_count():
    standard_rows, half_rows, support_eight_rows = 7, 1, 3
    volume_excess = (standard_rows * 112 + half_rows * 50
                     + support_eight_rows * 72 - len(POINTS))
    # A nonzero multiple of 72 cannot be reduced to the excess by one
    # half row of magnitude at most 14. Every zero position must occur
    # in an even number of standard rows.
    require(standard_rows % 2 == 1 and 0 <= volume_excess < 72 - 14)
    print("One half row and three rows of support eight: odd standard-row count")


def main():
    characters = {size: masks_of_size(size) for size in (2, 4, 10)}
    tables = {2: (30, 16, 6), 4: (10, 4, 2, -4, -22), 10: {3: 8, 4: 14}}
    check_tables(characters, tables)
    check_three_halves(characters, tables)
    check_two_small_slack_profiles()
    check_odd_standard_count()


if __name__ == "__main__":
    main()
