"""Independent exact check of illustrative examples and the local p-adic lemma."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import isqrt, log


def primes(n):
    marks = bytearray(b'\x01') * (n + 1)
    marks[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if marks[p]:
            marks[p*p:n+1:p] = b'\x00' * ((n-p*p)//p + 1)
    return [p for p, mark in enumerate(marks) if mark]


def verify_local():
    cases = 0
    for p in (3, 5, 7, 11, 13):
        for n in range(3, 160, 2):
            D = n*n - 4
            q, v = D, 0
            while q % p == 0:
                q //= p
                v += 1
            densities = Fraction(0)
            for k in range(1, 5):
                pk = p**k
                roots = sum((a*(n-a)-1) % pk == 0 for a in range(pk))
                if k <= v:
                    want = p**(k//2)
                elif v % 2 or pow(q, (p-1)//2, p) != 1:
                    want = 0
                else:
                    want = 2*p**(v//2)
                assert roots == want, (p, n, k, roots, want)
                densities += Fraction(roots, pk)
                cases += 1
            assert densities <= Fraction(2, p-1)
    print(f"Prime-power congruences checked: {cases}")


def check_pairs(M, triangular):
    cutoff = M*M
    small = primes(cutoff)
    witness_primes = Counter()
    pairs = accepted = 0
    total_log = small_log = big_log = 0.0
    for t in range(M//2+1, M+1):
        if t % 4 != 1:
            continue
        n = t*(t+1)//2 if triangular else t*t
        assert n <= cutoff and n % 2 == 1
        for a in range(1, n):
            pairs += 1
            orig = f = a*(n-a)-1
            total_log += log(orig)
            for p in small:
                if p*p > f:
                    break
                while f % p == 0:
                    small_log += log(p)
                    f //= p
            if f == 1:
                continue
            # Since orig < M^4, the tested primes suffice to prove f prime.
            if f <= cutoff:
                small_log += log(f)
            else:
                big_log += log(f)
                assert max(a, n-a) < f and (a*(n-a)-1) % f == 0
                accepted += 1
                witness_primes[f] += 1
    assert abs(total_log - small_log - big_log) < 1e-4
    assert max(witness_primes.values(), default=0) <= 2*sum(
        t % 4 == 1 for t in range(M//2+1, M+1)
    )
    target = "triangular" if triangular else "square"
    print(f"{target}: M={M}, pairs={pairs}, pairs with large prime={accepted}, "
          f"distinct large primes={len(witness_primes)}, "
          f"log mass fraction={big_log/total_log:.9f}")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--M", type=int, default=104)
    m = parser.parse_args().M
    assert 12 <= m <= 300, "Verifier is intended for modest examples."
    verify_local()
    for tri in (False, True):
        check_pairs(m, triangular=tri)
