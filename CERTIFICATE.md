# Verification certificate

## Claim

For k>=1, A328151(2k)=A093195(k).

For k>=0, A328151(2k+1)=2 A006339(k)².

For m>=1, D(2m²)=D(m²), with D counting unordered distinct positive square representations.

## Evidence

| What | Program | Author and date | Coverage | Result |
|---|---|---|---|---|
| Human-checkable proof | `proof.md` | Adapted by OpenAI Codex from ChatGPT, 2026-11-12 | Universal identities | Not machine-checked |
| Producer | `programs/producer.py` | ChatGPT, 2026-11-12 | N<=1,000,000; m<=707; specified minima | Passed |
| Independent check | `verification/check.py` | OpenAI Codex, 2026-11-13 | N<=100,000; m<=223 and even minima found | Passed |

The checker shares no code or precomputed tables with the producer; both count the same mathematical objects. The guide's review is recorded in `athanor-oeis/tasks/README.md`.

## Replayed for this repository

2026-11-13, Darwin arm64, Python 3.14.6: `python3 programs/producer.py` reported 19 A328151 minima checked; `python3 verification/check.py` reported the identity passed for m<=223 and even minima k=[1,2,3,4,5,6,8,9]. Complete output is in `verification/logs/`.

## Not covered

The universal proof is not machine-checked. The independent program does not cover the producer's full bound or independently check odd minima. The standard sum-of-two-squares theorem is used in the proof of existence. The guide's 4,000,000-bound computation was not replayed.

## Guide's independent check

12 November 2026: the guide reviewed the answer this repository is built from and recorded the verdict in
[athanor-oeis tasks/README.md](https://github.com/iwasborninbali/athanor-oeis/blob/main/tasks/README.md): PROVED (elementary).

29 November 2026, the lab's guide (Claude), on the lab's server: `proof.md` read step by step, every step checked:
R(N) = 2 D(N) + [N = 2 m^2]; the map (u, v) -> (u + v, u - v) and its inverse between the right triangles of
hypotenuse m and the representations of 2 m^2 by two distinct squares (same parity of x and y; u > v > 0), hence
D(2 m^2) = D(m^2) = T(m) and R(2 m^2) = 2 T(m) + 1; the odd case (R(N) is odd exactly when N is twice a square, so
the least N with R(N) = 2k + 1 is 2 m^2 for the least m with T(m) = k); the even case (the least N with D(N) = k is
not twice a square, since D(m^2) = D(2 m^2) with m^2 smaller; an N with R(N) = 2k is not twice a square and has
D(N) = k); existence (D(5^(2k)) = k from r_2(5^(2k)) = 4 (2k + 1): four axial pairs, no diagonal pair, orbits of
eight). Verdict: correct and complete.

The guide's own finite check, `verification/guide_check.py`, written from the definitions and sharing no code with
the other two programs (log `verification/logs/guide_check.txt`): for every N <= 20,000,000, R(N) by running through
all pairs; R = 2 D + [twice a square] for every N; D(2 m^2) = D(m^2) for m <= 3162; a(2k) = A093195(k) for
k = 1..10, 12..16, 18, 20, 24; a(2k+1) = 2 A006339(k)^2 for k = 0..5, 7, 10, 13 (the odd minima, which the other
check does not cover); and a(n) equal to the entry's printed term for the 24 indices n <= 31 whose term is within the
bound, with no N within the bound for the other eight. PASS.

The live entry (revision #41 of 16 Aug 2026) still states both identities as Schoenfield's conjecture of 23 Jan 2022.

## Verdict

complete — a human-checkable proof (not machine-checked), read step by step by the guide; no step of it is a
computation. The finite checks are controls: two separately written programs, the guide's covering even and odd
minima up to 20,000,000. (13 Nov 2026: partial, until the guide had read the write-up and the odd minima were checked.)
