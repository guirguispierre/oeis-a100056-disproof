# oeis-a100056-disproof

Counterexample to the optimality conjecture in [OEIS A100056](https://oeis.org/A100056).

## The conjecture

A054065 defines, for each `n`, a permutation `p(n)` of `1..n` by ordering the fractional parts `{h*tau}` for `h = 1..n`, where `tau` is the golden ratio. A100056 is the sum of the adjacent absolute differences of that permutation.

The OEIS entry conjectures:

> `a(n)` provides the maximum sum of difference terms of any permutation of `1` through `n`. A054065 (or reversals) give the optimal permutations and `a(n)` gives the sum.

## The disproof

The conjecture is **false already at `n = 5`**.

The OEIS A054065 entry gives

```text
p(5) = (5, 2, 4, 1, 3)
```

so

```text
|5-2| + |2-4| + |4-1| + |1-3| = 3 + 2 + 3 + 2 = 10,
```

matching A100056(5) = 10. But the permutation

```text
(3, 5, 1, 4, 2)
```

has adjacent-difference sum

```text
|3-5| + |5-1| + |1-4| + |4-2| = 2 + 4 + 3 + 2 = 11.
```

Thus A054065 is not an optimal permutation at `n = 5`, and A100056(5) is not the maximum.

The failure continues at `n = 6`:

```text
p(6) = (5, 2, 4, 1, 6, 3),  sum = 16
witness = (3, 6, 1, 5, 2, 4), sum = 17
```

`verify.py` exhaustively checks all `5!` and `6!` permutations, confirming that 11 and 17 really are the respective maxima. No floating-point computation, random search, or probabilistic primality test is involved in the counterexample arithmetic.

## Reproduce

```sh
python3 verify.py
```

Expected output:

```text
n = 5
  A054065 row: (5, 2, 4, 1, 3), difference sum 10
  counterexample permutation: (3, 5, 1, 4, 2), difference sum 11
  exhaustive optimum over 5! permutations: 11; first optimizer found: (2, 4, 1, 5, 3)
n = 6
  A054065 row: (5, 2, 4, 1, 6, 3), difference sum 16
  counterexample permutation: (3, 6, 1, 5, 2, 4), difference sum 17
  exhaustive optimum over 6! permutations: 17; first optimizer found: (3, 5, 1, 6, 2, 4)
```

## Status audit

As of November 27, 2026, the public OEIS entry still presents the optimality statement as a conjecture and does not note either counterexample. A focused web search found the general maximum-adjacent-difference problem discussed elsewhere, but no published correction specifically attached to A100056. This repository only claims the finite counterexamples verified above, not a new asymptotic formula or a complete classification of optimal permutations.

No OEIS editors or other external people have been contacted from this repository.
