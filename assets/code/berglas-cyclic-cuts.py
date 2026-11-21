"""One stack with cyclic cuts versus independent stacks, for a multi-deck "any card at any number" effect.

Every deck is a permutation of the 52 positions. A card sitting at position p makes the numbers in
B(p) = {p, p-1, 53-p, 52-p} succeed. With cards and numbers chosen uniformly, the success probability
of M decks is the average over the cards of |union of the M sets B| / 52.

* One stack, cyclic cuts: card c sits at s(c) = c in the memorized stack and at (c + d_j) mod 52 + 1 in
  deck j. The offsets d_j are searched exhaustively (d_1 = 0, by translation symmetry).
* Independent stacks: the rotation construction of the article. Cards 0..25 follow the odd position
  classes and cards 26..51 the even ones, each rotating through its classes from deck to deck, with the
  two cards of a class sitting at p and 53-p. The script checks that every deck is a permutation and
  that every card gets pairwise disjoint target sets for up to 13 decks, which reaches the ceiling
  204 M / 52^2 (204 is the sum of |B(p)| over the 52 positions).

Standard library only (Python 3.10+). The exhaustive search for 5 decks takes about 15 seconds.

Usage:  python berglas-cyclic-cuts.py
"""
from __future__ import annotations

from itertools import combinations

N = 52
DECKS_SHOWN = (2, 3, 4, 5)
SUM_OF_TARGETS = 204


def target_mask(p: int) -> int:
    """Bit k is set when the number k succeeds for a card at position p."""
    mask = 0
    for x in {p, p - 1, 53 - p, 52 - p}:        # a set: for p = 26 and 27 two elements coincide
        if 1 <= x <= N:
            mask |= 1 << x
    return mask


MASKS = {p: target_mask(p) for p in range(1, N + 1)}


def cyclic_coverage(offsets: tuple[int, ...]) -> tuple[float, int]:
    """Average coverage (uniform cards and numbers) and number of cards with pairwise disjoint sets."""
    total = 0
    disjoint = 0
    for s in range(N):
        union = 0
        size = 0
        for d in offsets:
            mask = MASKS[(s + d) % N + 1]
            union |= mask
            size += mask.bit_count()
        covered = union.bit_count()
        total += covered
        disjoint += size == covered
    return total / N / N, disjoint


def best_cyclic_offsets(m: int) -> tuple[float, tuple[int, ...]]:
    """Exhaustive search over the offsets (0, d_2, ..., d_m); returns the first best set found."""
    best_value = 0.0
    best_offsets: tuple[int, ...] = ()
    for rest in combinations(range(1, N), m - 1):
        offsets = (0, *rest)
        value, _ = cyclic_coverage(offsets)
        if value > best_value + 1e-12:
            best_value, best_offsets = value, offsets
    return best_value, best_offsets


def rotation_decks(m: int) -> list[list[int]]:
    """decks[j][card] = position of the card in deck j (the construction of Section 4)."""
    decks = []
    for j in range(m):
        deck = [0] * N
        for i in range(26):
            k_odd = 2 * ((i // 2 + j) % 13) + 1
            k_even = 2 * ((i // 2 + j) % 13) + 2
            deck[i] = (k_odd, 53 - k_odd)[i % 2]
            deck[26 + i] = (k_even, 53 - k_even)[i % 2]
        decks.append(deck)
    return decks


def independent_coverage(m: int) -> float:
    """Average coverage of the rotation decks; also checks permutations and disjointness."""
    decks = rotation_decks(m)
    for deck in decks:
        assert sorted(deck) == list(range(1, N + 1)), "a deck is not a permutation"
    total = 0
    for c in range(N):
        union = 0
        size = 0
        for deck in decks:
            mask = MASKS[deck[c]]
            union |= mask
            size += mask.bit_count()
        assert size == union.bit_count(), "overlapping target sets"
        total += union.bit_count()
    return total / N / N


def main() -> None:
    for m in range(1, 14):
        assert abs(independent_coverage(m) - SUM_OF_TARGETS * m / N**2) < 1e-12
    print("independent stacks reach the ceiling 204 M / 52^2 for every M from 1 to 13")

    value, disjoint = cyclic_coverage((0, 7, 10, 14, 16))
    print(f"offsets 0, 7, 10, 14, 16: {value * 100:.2f}% on average, "
          f"{disjoint} of {N} cards with five pairwise disjoint sets")
    print()
    print("| Decks M | One memorized order (cuts) | M different orders | Lost with one order (points) |")
    print("| ---: | ---: | ---: | ---: |")
    for m in DECKS_SHOWN:
        cyclic, offsets = best_cyclic_offsets(m)
        independent = independent_coverage(m)
        print(f"| {m} | {cyclic * 100:.2f}% | {independent * 100:.2f}% | "
              f"{(independent - cyclic) * 100:.2f} points |   best offsets {offsets}")


if __name__ == "__main__":
    main()
