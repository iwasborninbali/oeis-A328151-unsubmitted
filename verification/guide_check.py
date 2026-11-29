#!/usr/bin/env python3
"""The guide's own finite check of both identities (29 Nov 2026), written from the definitions; it shares no code
with programs/producer.py or verification/check.py.

For every N <= BOUND it counts R(N), the ordered pairs of positive integers (x, y) with x^2 + y^2 = N, by running
through all pairs. From R it takes D(N) = (R(N) - [N is twice a square]) / 2 only after testing, for every N, that
this equals a direct count of the pairs with x < y; and T(m) = D(m^2). Then for every index whose minimum lies
within the bound it compares
    a(2k)   = least N with R(N) = 2k     with  A093195(k) = least N with D(N) = k,
    a(2k+1) = least N with R(N) = 2k+1   with  2 * A006339(k)^2, A006339(k) = least m with T(m) = k,
and the values a(n) with the 32 terms printed in the OEIS entry's DATA lines (copied from the entry on 29 Nov 2026).
A finite check proves nothing about all n; the proof is proof.md.
"""
from math import isqrt
BOUND = 20_000_000
R = bytearray(BOUND + 1); Dd = bytearray(BOUND + 1)
r = isqrt(BOUND)
for x in range(1, r + 1):
    xx = x * x
    for y in range(1, isqrt(BOUND - xx) + 1):
        N = xx + y * y
        R[N] += 1
        if x < y: Dd[N] += 1
twice_square = bytearray(BOUND + 1)
m = 1
while 2 * m * m <= BOUND: twice_square[2 * m * m] = 1; m += 1
firstR, firstD = {}, {}
for N in range(BOUND + 1):
    assert R[N] == 2 * Dd[N] + twice_square[N], N               # R = 2D + [N = 2 m^2], for every N
    firstR.setdefault(R[N], N)
    if N > 0: firstD.setdefault(Dd[N], N)
firstT = {}
for m in range(1, isqrt(BOUND) + 1):
    firstT.setdefault(Dd[m * m], m)
for m in range(1, isqrt(BOUND // 2) + 1):
    assert Dd[2 * m * m] == Dd[m * m], m                         # D(2 m^2) = D(m^2) = T(m)
even = sorted(k for k in firstD if k >= 1)
for k in even:
    assert firstR.get(2 * k) == firstD[k], (k, firstR.get(2 * k), firstD[k])
assert all(n // 2 in firstD for n in firstR if n % 2 == 0 and n >= 2)
odd = sorted(k for k in firstT if 2 * firstT[k] ** 2 <= BOUND)
for k in odd:
    assert firstR.get(2 * k + 1) == 2 * firstT[k] ** 2, (k, firstR.get(2 * k + 1), firstT[k])
assert all((n - 1) // 2 in odd for n in firstR if n % 2 == 1)
oeis = [0, 2, 5, 50, 65, 1250, 325, 31250, 1105, 8450, 8125, 19531250, 5525, 488281250, 105625, 211250, 27625,
        305175781250, 71825, 7629394531250, 138125, 5281250, 126953125, 4768371582031250, 160225, 35701250, 1221025,
        2442050, 3453125, 74505805969238281250, 1795625, 1862645149230957031250]   # a(0..31), the entry's DATA lines
compared = []
for n, v in enumerate(oeis):
    if v <= BOUND:
        assert firstR.get(n) == v, (n, firstR.get(n), v); compared.append(n)
    else:
        assert n not in firstR, (n, firstR[n], v)                 # the entry's term is above the bound: none found below
print(f"a(n) equals the entry's term for n = {compared}; for the other n <= 31 no N within the bound has R(N) = n")
print(f"bound {BOUND}: R = 2D + [twice a square] for every N; D(2m^2) = D(m^2) for m <= {isqrt(BOUND // 2)}")
print(f"even identity a(2k) = A093195(k): k = {even}")
print(f"odd identity a(2k+1) = 2*A006339(k)^2: k = {odd}")
print("a(n) found within the bound:", {n: firstR[n] for n in sorted(firstR)})
print("PASS")
