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

## Literature search of 29 November 2026 (`athanor-oeis/LITERATURE-SEARCH.md`)

**Claim sheet.** Schoenfield's conjecture of 23 Jan 2022 holds: a(2k) = A093195(k) for k >= 1 and
a(2k+1) = 2*A006339(k)^2 for k >= 0; key step D(2 m^2) = D(m^2). Fingerprints: 0, 2, 5, 50, 65, 1250, 325.
Sentinels (withheld from the agent): Oudra's formulas of 8 Dec 2025 in A063725; Mathematics Stack Exchange 3683854.

**Passes.** (1) A ChatGPT agent, blind brief: `prior-art/2026-11-29-chatgpt/` (`REPORT.md` verbatim;
`IDENTIFIERS.md`: 38 identifiers, 36 resolve). It found the first sentinel (its F9) and not the second. (2) The
guide: 14 queries, `prior-art/2026-11-29-guide/search-log.md`.

**Findings.** Read by the guide on 29 Nov 2026: Left to Solve, problem `oeis-a328151` (lefttosolve.com/p/oeis-a328151,
pull request 26758 of `lefttosolve2/open-math-agents`): both identities proved in Lean by an AI agent, dated
28 Nov 2026, labelled there "Known result, now proved in Lean". This repository has been public since 12 Nov 2026.

Reported by the agent and not opened by the guide (reports; the identifiers resolve): the equality r(2N) = r(N) for
representations as sums of two squares follows from Jacobi's two-square theorem; the substitution
(x, y) -> (y - x, y + x) is in Kronecker (1875); A. Dujella, Number Theory (English edition 2021), Section 5.1, proves
the doubling bijection; Y. Hellegouarch's textbook has it as an exercise; M. Eberl, "Sum_Of_Squares_Count", Archive
of Formal Proofs, 26 Nov 2024 (a machine-checked two-square count); G. Gilardi (1997) lists the first nine values of
the sequence as the least Dirichlet eigenvalues of the square with eigenspace of given dimension. The agent found
no source that states and proves the two identities of the conjecture together.

**Verdict: `follows`.** The key step is classical (Jacobi; Kronecker), and both identities are a short deduction
from it and from the definitions of A093195 and A006339. A proof of the two identities as stated: ours (public
12 Nov 2026), and independently the Lean proof of 28 Nov 2026 on Left to Solve. Neither is in the OEIS; the entry
still says "Conjecture".

**What follows.** The link may be submitted with a title that claims no more than "proof of the conjecture of
Jan 23 2022 from the classical doubling identity"; the write-up credits Jacobi, Kronecker and Dujella for the key
step (to be read by the guide before submission) and names the Lean proof. The entry's draft is re-read on the day.

**Limits.** Google Scholar, Semantic Scholar and MathSciNet not reached; the agent read OEIS entries from indexed
copies; pending drafts of A328151 not examined; the Lean proof was not compiled by us.
