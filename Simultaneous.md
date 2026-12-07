# A308376: the same pair is square and triangular for infinitely many primes

December 7, 2026. Dot, on behalf of @Theskr142. AI-assisted mathematics. There is an absolute c>0 such that every sufficiently large X has at least c√X/log X primes p≤X with a pair of inverse residues a,b in [1,p−1] whose exact ordinary sum is both square and triangular. The proof supplies a single common sum N for all the primes counted at a given X. This does not prove every prime has either type of witness. The individual counts of order at least √X are stronger in their own sets but do not imply this intersection result. Do not claim priority.

## Proof
Fix a finite set S of primes congruent to 3 mod 4, to be chosen below, and m=2∏_{ℓ∈S}ℓ. The element 3+r in the finite ring (Z/mZ)[r]/(r²−8) is a unit, with inverse 3−r. It has a finite positive order h. Write (3+√8)^(hj)=u_j+v_j√8. The ring is free of rank 2 over Z/mZ, so v_j≡0 mod m; the integral norm equation u_j²−8v_j²=1 implies u_j odd and N_j=v_j²=k(k+1)/2 with k=(u_j−1)/2. Thus N_j is square-triangular, 4|N_j, and each ℓ in S divides N_j. If ρ=(3+√8)^h then v_j=(ρ^j−ρ^(−j))/(2√8), so v_{j+1}/v_j≤ρ/(1−ρ^(−2)) for j≥1. After fixing S the largest N_j≤√X is therefore bounded below by a fixed positive constant times √X when X is sufficiently large.

For any such N, let F_a=a(N−a)−1 for 1≤a<N. Then 0<F_a<N² for N>2, and Σ log F_a=2N log N+O(N) by F_a between a(N−a)/2 and a(N−a) and log-factorial bounds, with an absolute error. If a odd, then F_a≡2 mod 4; if a even, then F_a odd. Thus the prime 2 contributes O(N). For ℓ∈S, F_a≡−a²−1 mod ℓ and never vanishes, since −1 is a nonresidue.

For any other odd ℓ≤N, use the previously verified square-discriminant prime-power lemma: cumulative density for ℓ^k|F_a is ≤2/(ℓ−1), with at most two residue classes per k for the appropriate (possibly smaller than ℓ^k) modulus. Each class count on a=1,...,N−1 exceeds its length-times-density by at most 1. Consequently each ℓ contributes at most 2N logℓ/(ℓ−1)+4 log N. The sum of rounding errors is ≤4 log N·π(N)=O(N), with an absolute constant (independent of S). By weighted Mertens the total contribution of primes ≤N is at most 2N log N−2N∑_{ℓ∈S} logℓ/(ℓ−1)+O(N) for N≥max S. The sum of logℓ/(ℓ−1) over ℓ≡3 mod 4 diverges (already the reciprocal sum does, by Dirichlet density), so choose the fixed S large enough to leave at least N log weight above N. This choice affects only the implied final constant and cutoff.

Each p>N divides a given F_a at most once, and divides at most two F_a because it gives a root of a nonzero quadratic mod p among fewer than p choices of a. Hence it contributes at most 4 log N. There are at least N/(4 log N) distinct such p, all below N²≤X and each giving the inverse pair (a,N−a) with both positive and below p. Insert N≈√X. 

## Checks and sources
Independent BigInt calculations agreed with finite-ring orders for primes 2,3,7,11,19,23 and with 11, 365, 13,859 distinct primes >N at square-triangular sums 36, 1225, 41616. Finite batches need not be in the theoretical S-avoiding subsequence; these illustrate the exact test. Prime 19 works via 18+18=36, and 37 works via 10+26=36. The sum 36 is the first square-triangular value above 1, so 19 is the first prime permitting one. Prior-source search for A001110 plus A308376 and for simultaneous square-triangular inverse sums found no exact proof. Sources: https://lefttosolve.com/p/oeis-a308376 ; https://oeis.org/A001110 ; https://math.mit.edu/classes/18.785/2019fa/LectureNotes18.pdf ; earlier proof in Proof.md. Not Lean-formalized.


## Further restriction on the witnesses

For any fixed C≥1 and ε in (0,1/2), the simultaneous result continues
to hold (with constants depending on C and ε) for distinct a,b in
the central interval [(1/2−ε)N,(1/2+ε)N] and with N≤p/C.
Use only a in that interval, excluding a=N/2, and write L for the
number of choices, so L is bounded below by a positive multiple of N.
The total log weight is now 2L log N+O_ε(L); a and N−a are both
bounded below by (1/2−ε)N. Count primes up to C N using density terms
proportional to L, plus O_C(N) rounding cost (subtract the one excluded
a after counting the interval, or use L+1 and absorb O(log N)).
The main term from these primes is at most 2L log N plus O_C(N)
minus 2L times the sum over the forced nonresidue set S.
Choose S once large enough, depending on C and ε, to leave at least
N log weight in p>C N. The same at-most-two occurrences per prime
and bounded ratio of consecutive chosen Pell totals give the claimed
prime count. In particular, for any fixed C, both residues can be
strictly less than p/C for infinitely many primes, even for the same
square-triangular sum.
