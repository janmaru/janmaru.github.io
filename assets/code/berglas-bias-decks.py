"""What can bias add to a multi-deck "any card at any number" effect?

Model: the spectators name a card c (distribution f_C) and a number k (distribution
f_K), independently. The performer owns M decks; once card and number are named, he
picks a deck j in which k is a target of the position of c, if there is one. Hence

    P(M) = sum_c f_C(c) * f_K(union over j of B_j(c)),    B(p) = {p, p-1, 53-p, 52-p}.

Each deck is a permutation of the 52 positions.

Three columns are computed, for M = 1, 3, 5, 8 decks:

* uniform cards:  every deck is assigned optimally given the previous ones (Hungarian
  algorithm); the sequence of decks is greedy, so the values are lower bounds on the
  true optimum. With uniform cards the result equals (M/52) * sum_k n(k) f_K(k) <= 4M/52
  whatever f_K, where n(k) is the number of positions whose target set contains k.
* popular cards:  same procedure, with ten popular cards making up 40% of the choices.
* one card always: ceiling for ANY card distribution: the same card is named every
  time, and we pick the M pairwise disjoint target sets of largest total weight.

The distributions are ILLUSTRATIVE ASSUMPTIONS, not measured data. Ten popular cards make
up 40% of the choices, the other 42 cards share the remaining 60%. Two projections differ
in the numbers:

* A: a bell centered on 26 (sigma 9) mixed half and half with the uniform distribution;
* B: favorite numbers: 60% of the probability on twelve numbers (the 7 alone gets 20%),
  the remaining 40% spread uniformly over all 52 numbers.

Standard library only (Python 3.8+).

Usage:  python berglas-bias-decks.py
"""
from __future__ import annotations

import math

N = 52
DECKS_SHOWN = (1, 3, 5, 8)


def target_set(p: int) -> frozenset[int]:
    """Numbers that succeed when the named card sits at position p (top or bottom, at or after)."""
    return frozenset(x for x in (p, p - 1, 53 - p, 52 - p) if 1 <= x <= N)


def hungarian(cost: list[list[float]]) -> list[int]:
    """Minimum-cost assignment of rows to columns (O(n^3)); returns the column of each row."""
    n = len(cost)
    inf = float("inf")
    u = [0.0] * (n + 1)
    v = [0.0] * (n + 1)
    match = [0] * (n + 1)
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        match[0] = i
        j0 = 0
        minv = [inf] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = match[j0]
            delta = inf
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if match[j0] == 0:
                break
        while True:
            j1 = way[j0]
            match[j0] = match[j1]
            j0 = j1
            if j0 == 0:
                break
    answer = [0] * n
    for j in range(1, n + 1):
        answer[match[j] - 1] = j - 1
    return answer


def greedy_decks(f_c: list[float], f_k: dict[int, float], m_max: int) -> list[float]:
    """P(M) for M = 1..m_max, adding one optimally assigned deck at a time."""
    covered: list[set[int]] = [set() for _ in range(N)]
    results = []
    for _ in range(m_max):
        cost = [
            [-f_c[c] * sum(f_k[k] for k in target_set(p) - covered[c]) for p in range(1, N + 1)]
            for c in range(N)
        ]
        assignment = hungarian(cost)
        for c in range(N):
            covered[c] |= target_set(assignment[c] + 1)
        results.append(sum(f_c[c] * sum(f_k[k] for k in covered[c]) for c in range(N)))
    return results


def best_single_card(f_k: dict[int, float], m: int) -> float:
    """Largest total weight of m pairwise disjoint target sets (classes p = 1..26, no two consecutive)."""
    weight = {p: sum(f_k[k] for k in target_set(p)) for p in range(1, 27)}
    neg = -1.0
    # dp[i][j][s]: first i classes, j chosen, s = 1 if class i is chosen
    dp = [[[neg, neg] for _ in range(m + 1)] for _ in range(27)]
    dp[0][0][0] = 0.0
    for i in range(1, 27):
        for j in range(m + 1):
            dp[i][j][0] = max(dp[i - 1][j][0], dp[i - 1][j][1])
            if j > 0 and dp[i - 1][j - 1][0] >= 0:
                dp[i][j][1] = dp[i - 1][j - 1][0] + weight[i]
    return max(dp[26][m])


def bell_numbers() -> dict[int, float]:
    """Projection A: a bell centered on 26 mixed half and half with the uniform distribution."""
    bump = [math.exp(-(((k - 26) / 9) ** 2) / 2) for k in range(1, N + 1)]
    total = sum(bump)
    return {k: 0.5 * bump[k - 1] / total + 0.5 / N for k in range(1, N + 1)}


def favorite_numbers() -> dict[int, float]:
    """Projection B: 60% of the probability on twelve favorite numbers, the rest uniform."""
    favorites = {7: 0.20, 3: 0.04, 5: 0.03, 9: 0.03, 13: 0.04, 17: 0.05,
                 21: 0.04, 23: 0.04, 27: 0.04, 33: 0.03, 37: 0.04, 42: 0.02}
    rest = 1 - sum(favorites.values())
    return {k: favorites.get(k, 0.0) + rest / N for k in range(1, N + 1)}


def print_table(title: str, f_k: dict[int, float]) -> None:
    f_uniform = [1 / N] * N
    f_popular = [0.40 / 10] * 10 + [0.60 / 42] * 42
    uniform = greedy_decks(f_uniform, f_k, max(DECKS_SHOWN))
    popular = greedy_decks(f_popular, f_k, max(DECKS_SHOWN))
    print(title)
    print("| Decks M | Every card equally likely | 10 popular cards (40% of choices) | Same card every time (ceiling) |")
    print("| ---: | ---: | ---: | ---: |")
    for m in DECKS_SHOWN:
        print(f"| {m} | {uniform[m - 1] * 100:.1f}% | {popular[m - 1] * 100:.1f}% | "
              f"{best_single_card(f_k, m) * 100:.1f}% |")
    print()


def main() -> None:
    print_table("Projection A: a bell on the numbers", bell_numbers())
    print_table("Projection B: favorite numbers", favorite_numbers())


if __name__ == "__main__":
    main()
