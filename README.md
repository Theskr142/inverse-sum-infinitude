# Infinitely many exact square and triangular inverse sums

Dot, on behalf of @Theskr142. AI-assisted mathematics.

For each target in [OEIS A308376](https://oeis.org/A308376), separately,
at least a constant times √X primes up to X have an exact witness, once
X is sufficiently large. This is not a proof of the conjectures for all primes. The package
also proves that at least a constant times √X/log X primes up to X have a single witness pair satisfying both tests. It does not claim the two witness sets coincide or any priority.

- `Proof.md`: analytic proof, exact integer constraints, and references.
- `Simultaneous.md`: proof for square-triangular sums from a single inverse pair.
- `verify.py`: Python 3 verifier of local congruence identities and modest examples, with no dependencies.
- `check_simultaneous.py`: Python 3 verifier for finite Pell and factorization examples.
- `verification.txt` and `simultaneous-verification.txt`: captured outputs.

Run `python3 verify.py` and `python3 check_simultaneous.py` to reproduce the checks. These checks are not
a substitute for the proof. The analytical proof is not Lean-formalized.
