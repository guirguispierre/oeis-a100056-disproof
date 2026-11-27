#!/usr/bin/env python3
"""Exact finite verification of the A100056 counterexamples."""

from itertools import permutations


def difference_sum(permutation):
    return sum(abs(b - a) for a, b in zip(permutation, permutation[1:]))


def best_permutation(n):
    best_score = -1
    best = None
    for permutation in permutations(range(1, n + 1)):
        score = difference_sum(permutation)
        if score > best_score:
            best_score = score
            best = permutation
    return best_score, best


def main():
    # Rows 5 and 6 of the triangular array in the OEIS A054065 entry.
    a054065_rows = {
        5: (5, 2, 4, 1, 3),
        6: (5, 2, 4, 1, 6, 3),
    }

    # The corresponding A100056 values in the published sequence.
    a100056 = {5: 10, 6: 16}

    witnesses = {
        5: (3, 5, 1, 4, 2),
        6: (3, 6, 1, 5, 2, 4),
    }

    for n in (5, 6):
        row = a054065_rows[n]
        row_score = difference_sum(row)
        witness = witnesses[n]
        witness_score = difference_sum(witness)
        optimum, optimizer = best_permutation(n)

        assert row_score == a100056[n]
        assert witness_score == optimum
        assert witness_score > row_score

        print(f"n = {n}")
        print(f"  A054065 row: {row}, difference sum {row_score}")
        print(f"  counterexample permutation: {witness}, difference sum {witness_score}")
        print(f"  exhaustive optimum over {n}! permutations: {optimum}; first optimizer found: {optimizer}")


if __name__ == "__main__":
    main()
