# Prior art and credit

On 2026-11-13, `https://oeis.org/search?q=id:A328151&fmt=text` returned one entry, retaining Jon E. Schoenfield's 2022 conjecture and Chai Wah Wu's 2024 parity observation. The reviewed answer attributes A093195 to Lekraj Beedassy and A006339 to David W. Wilson, with a computational formula by Albert H. Mao. ChatGPT supplied the proof in 2026; Claude Code reviewed it. Its reported literature search was not exhaustive; earlier publication of this proof has not been excluded. The standard sum-of-two-squares theorem supplies the existence step.

## Read by the guide on 29 November 2026 (before submission)

- OEIS A328151, revision #41 of 16 Aug 2026: the two identities are still Jon E. Schoenfield's conjecture of 23 Jan 2022;
  Chai Wah Wu's comment of 28 Jun 2024 (a(n) is twice a square exactly when n is odd) is one half of the odd case.
- The key equality D(2 m^2) = D(m^2) is not new. (1) OEIS A063725 has, in Ridouane Oudra's formulas of 8 Dec 2025,
  "a(2*n) = a(n) + A143259(n)" (A143259 is 1 on squares, -1 on twice squares, 0 otherwise); at n = m^2 this is
  R(2 m^2) = R(m^2) + 1, which is the equality. The entry gives no proof. (2) Mathematics Stack Exchange 3683854,
  "Does a^2 + b^2 = 2 c^2 have any integer solution?": the comment by richrow of 24 May 2020 gives the same map,
  ((a+b)/2, (a-b)/2) with a = m + n, b = m - n from Pythagorean triples. (Both found by the independent agent on
  15 Nov 2026 and read by the guide through the OEIS and the Stack Exchange API.)
- What this repository adds: the complete proof of both identities of the conjecture (the minimality arguments for
  the even and the odd indices and the existence of the minima), with the bijection credited as above. No earlier
  proof of the conjecture itself was found; the search is not exhaustive.
