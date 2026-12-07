"""Exact numerical checks associated with Simultaneous.md."""
from math import isqrt
from verify import primes


def ring_order(p):
    u, v = 1, 0
    for h in range(1, p*p + 1):
        u, v = (3*u + 8*v) % p, (u + 3*v) % p
        if (u, v) == (1, 0):
            return h
    raise AssertionError(p)


def witness_primes(n):
    seen = set()
    small = primes(n)
    for a in range(1, n//2+1):
        x = a*(n-a)-1
        for p in small:
            if p*p > x:
                break
            while x % p == 0:
                x //= p
        if x > n:
            assert max(a, n-a) < x and (a*(n-a)-1) % x == 0
            seen.add(x)
    return len(seen)


ps = (2, 3, 7, 11, 19, 23)
assert [ring_order(p) for p in ps] == [2, 4, 3, 12, 20, 11]
print("Pell ring orders verified at", ps)
u, v = 1, 0
for i in range(1, 5):
    u, v = 3*u+8*v, u+3*v
    n, t = v*v, (u-1)//2
    assert u*u-8*v*v == 1 and n == t*(t+1)//2
    if i >= 2:
        c = witness_primes(n)
        assert c == {36:11, 1225:365, 41616:13859}[n]
        print(f"N={n}: {c} distinct p>N")
