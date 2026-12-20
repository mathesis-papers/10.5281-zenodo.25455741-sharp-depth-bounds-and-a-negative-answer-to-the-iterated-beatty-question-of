"""Finite comparisons for compositions of Beatty maps with square-root moduli."""
from itertools import product
from math import isqrt


def image(word, limit):
    values = set(range(1, limit + 1))
    for d in reversed(word):
        values = {isqrt(d * k * k) for k in values}
        values = {k for k in values if k <= limit}
    return values


def tests(word, x):
    # All moduli exceed 4/3, so the geometric error bound is below 3.
    previous, prefix, original = x, 1, True
    for d in word:
        prefix *= d
        q = isqrt(x * x // prefix)
        possible = [q + c for c in (1, 2, 3)
                    if previous**2 < d * (q + c)**2 < (previous + 1)**2]
        if not possible:
            return False, False
        previous, = possible
        original = original and previous == q + 1
    return True, original


def compare(word, limit):
    true_range = image(word, limit)
    misses = 0
    for x in range(1, limit + 1):
        corrected, original = tests(word, x)
        if corrected != (x in true_range) or (original and not corrected):
            raise ValueError((word, x, original, corrected))
        misses += corrected and not original
    if min(word) > 4 and misses:
        raise ValueError((word, misses))
    return misses


def main():
    alphabet = (2, 3, 5, 6, 7)
    print("Ordered moduli sqrt(d) with d in", alphabet)
    for n in range(1, 5):
        misses = sum(compare(word, 512) for word in product(alphabet, repeat=n))
        print(f"Depth {n}, targets 1-512, {512*5**n} comparisons, "
              f"{misses} original false negatives")
    counts = {d: sum(compare((d,) * n, 512) for n in range(1, 9))
              for d in alphabet}
    print("Separate constant series, depths 1-8, targets 1-512")
    print("Original false negatives by radicand", counts)
    for n in range(3, 9):
        if tests((2,) * n, 2) != (True, False):
            raise ValueError(n)
    print("Corrected test agrees with enumeration throughout.")
    print("The original test has no false positives in these ranges.")


if __name__ == "__main__":
    main()
