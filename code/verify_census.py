#!/usr/bin/env python3
"""Independent verification of the k=3,4 exception lists (Erdos #493).

1. Independent numpy census to X=10^6 (slice marking per (a,b) / (a,b,c),
   no shared code with census.c) reproduces both exception lists up to 10^6.
2. Every listed exception n <= 10^5 is confirmed non-representable by a
   per-n equation solver: n = abc-a-b-c iff (n+a+b) is divisible by ab-1
   with quotient c>=b (and analogously for k=4); all a<=b (resp. a<=b<=c)
   are enumerated.  Conversely every non-exception n<=2000 is given an
   explicit witness tuple by the same solver.
3. Lists are strictly increasing, within [0,10^9]; counts by decade printed.
4. Negative controls: inserting a represented number / deleting an
   exception must be detected by check 1's comparison.  Prints PASS.
"""
import sys
import numpy as np

def load(k):
    with open(f"data/exceptions_k{k}_to_1e9.txt") as f:
        return [int(x) for x in f if x.strip()]

def census_py(X, K):
    rep = np.zeros(X + 1, dtype=bool)
    if K == 3:
        a = 2
        while a**3 - 3 * a <= X:
            b = a
            while b * (a * b - 1) - (a + b) <= X:
                step = a * b - 1; v0 = b * step - (a + b)
                if v0 < 0:
                    v0 += (( -v0 + step - 1) // step) * step
                rep[v0:X + 1:step] = True
                b += 1
            a += 1
    else:
        a = 2
        while a**4 - 4 * a <= X:
            b = a
            while a * b**3 - (a + 3 * b) <= X:
                c = b
                while c * (a * b * c - 1) - (a + b + c) <= X:
                    step = a * b * c - 1; v0 = c * step - (a + b + c)
                    if v0 < 0:
                        v0 += ((-v0 + step - 1) // step) * step
                    rep[v0:X + 1:step] = True
                    c += 1
                b += 1
            a += 1
    return [int(v) for v in np.nonzero(~rep)[0]]

def witness(n, K):
    """Return tuple a_i>=2 with prod-sum=n, or None (exhaustive)."""
    if K == 3:
        a = 2
        while a**3 - 3 * a <= n:
            b = a
            while b * (a * b - 1) - (a + b) <= n:
                step = a * b - 1
                if (n + a + b) % step == 0:
                    c = (n + a + b) // step
                    if c >= b:
                        return (a, b, c)
                b += 1
            a += 1
    else:
        a = 2
        while a**4 - 4 * a <= n:
            b = a
            while a * b**3 - (a + 3 * b) <= n:
                c = b
                while c * (a * b * c - 1) - (a + b + c) <= n:
                    step = a * b * c - 1
                    if (n + a + b + c) % step == 0:
                        d = (n + a + b + c) // step
                        if d >= c:
                            return (a, b, c, d)
                    c += 1
                b += 1
            a += 1
    return None

def main():
    for K in (3, 4):
        exc = load(K)
        assert exc == sorted(set(exc)) and 0 <= exc[0] and exc[-1] <= 10**9
        py = census_py(10**6, K)
        assert [e for e in exc if e <= 10**6] == py, f"prefix mismatch k={K}"
        print(f"k={K}: independent census to 10^6 agrees ({len(py)} exceptions)")
        small = [e for e in exc if e <= 10**5]
        for n in small:
            assert witness(n, K) is None, (K, n)
        print(f"k={K}: all {len(small)} exceptions <=10^5 confirmed by per-n solver")
        excset = set(exc)
        for n in range(2001):
            w = witness(n, K)
            if n in excset:
                assert w is None
            else:
                assert w is not None
                prod = 1
                for x in w: prod *= x
                assert prod - sum(w) == n and all(x >= 2 for x in w)
        print(f"k={K}: witness/non-witness dichotomy verified for all n<=2000")
        for bound in (10, 100, 1000, 10**4, 10**5, 10**6, 10**7, 10**8, 10**9):
            sub = [e for e in exc if e <= bound]
            print(f"  k={K} <= {bound}: exceptions={len(sub)} largest={sub[-1] if sub else -1}")
        # negative controls against the 10^6 comparison
        fake = sorted([e for e in exc if e <= 10**6] + [2 if K == 3 else 8])
        assert fake != py
        dropped = [e for e in exc if e <= 10**6][:-1]
        assert dropped != py
        print(f"k={K}: negative controls (inserted/deleted exception) detected")
    print("PASS")

if __name__ == "__main__":
    main()
