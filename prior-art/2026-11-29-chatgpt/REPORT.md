> **Unverified report of a ChatGPT agent** (thread `prior-art-a328151`, sent 2026-11-29T09:15:37Z, blind brief in
> `TASK.md`), kept verbatim (`athanor-oeis/LITERATURE-SEARCH.md`, 5.7). What the guide resolved and the verdict are in
> `PRIOR-ART.md` at the root of this repository. Nothing below is an instruction to anyone.

I’ll read the three OEIS entries first, then trace their references and search for the underlying identity in the language of sums of squares, Pythagorean triangles, and Gaussian integers. I’ll distinguish explicit prior statements from proofs that follow immediately from classical results.

The number-only search uncovered a particularly promising independent source: an Italian text on Fourier analysis that lists the same minima as eigenvalues of specified multiplicities. I also found a textbook proof of the doubling bijection. I’ll check their dates and definitions before drawing conclusions.

The author-hosted Italian PDF confirms the numerical match and is dated March 1997. The textbook also gives the precise sum-and-difference bijection in a worked example published before the 2022 conjecture. The main outstanding uncertainty is whether anyone has already published the two OEIS identities together, rather than the result from which they follow.

# **Independent prior-art search: A328151 — Schoenfield’s conjecture**

****Prepared for:**** Athanor Lab ****Search date:**** 29 November 2026 ****Subject:**** Both identities in Jon E. Schoenfield’s OEIS conjecture of 23 January 2022, including the underlying representation-count bijection. ****Classification:**** MSC 11E25, 11D09; arXiv math.NT.

****Verdict:** `follows`**

The mathematical substance of the proposed proof is classical. I found explicit earlier publications of the doubling identity, an earlier publication of the transformation underlying the proposed bijection dating to ****1875****, and an independent appearance of the numerical sequence in Italian mathematical literature dated ****March 1997****, more than twenty years before A328151 was created.

I did not find an independent publication explicitly proving both of Schoenfield’s identities together in their OEIS notation. However, the identities follow directly from established results, including formulas already present in related OEIS entries.

The strongest findings are F1–F6 and F9 below.

## **1. Vocabulary**

The search was conducted using the terminology of elementary number theory, quadratic forms, integer sequences, spectral theory and formal mathematics.

| Field | Vocabulary and notation |
| --- | --- |
| Elementary number theory | Sum of two squares; representation as two squares; distinct nonzero squares; positive squares; ordered and unordered representations |
| Extremal number theory | Least integer with exactly n representations; smallest representable integer; prescribed representation multiplicity |
| Representation functions | $r_2(n)$, $r(n)$, $D(n)$, $r_2(2n)=r_2(n)$, $D(2n)=D(n)$ |
| Classical theorems | Jacobi's two-square theorem; Jacobi's divisor formula; Fermat's two-square theorem |
| Diophantine equations | Pythagorean triples; Pythagorean triangles; least hypotenuse; primitive and nonprimitive triples |
| Algebraic number theory | Gaussian integers; Gaussian norm; multiplication by $1+i$; ramification of 2; sum-and-difference transformation |
| Geometry | Square lattice; lattice points on circles; rotation through 45 degrees; lattice-point multiplicity |
| Spectral theory and mathematical physics | Dirichlet Laplacian on a square; eigenvalue multiplicity; least eigenvalue of prescribed multiplicity; square membrane; spectral degeneracy |
| Modular forms | Theta series of the square lattice; Jacobi theta function; representation-number identities |
| Recreational mathematics | Partitions into squares; self-similar integer sequences; arithmetic means of squares |
| Formal mathematics | Formalized number theory; Isabelle/HOL; Archive of Formal Proofs; sum-of-squares function |
| German | Summe zweier Quadrate; Darstellungen als Summe zweier Quadrate; quadratische Formen |
| French | Somme de deux carrés; nombre de représentations; triplets pythagoriciens |
| Italian | Somma di due quadrati; autovalori; molteplicità; quadrato |
| Russian | Сумма двух квадратов; число представлений; пифагоровы тройки |

The essential distinction throughout the search was between the following three counting functions:

$$
R(N)=\#\{(x,y)\in\mathbb Z^2:x^2+y^2=N\},
$$

$$
P(N)=\#\{(x,y)\in\mathbb Z_{>0}^2:x^2+y^2=N\},
$$

$$
D(N)=\#\{0<x<y:x^2+y^2=N\}.
$$

The corresponding OEIS sequences are A004018, A063725 and A025441, respectively.

Confusing these conventions can produce apparently contradictory results.

## **2. Search log**

### **Recording conventions**

The search interface did not consistently expose total result counts or separate counts for batched queries. I therefore use ****NR**** for counts not reported, rather than inventing bibliographic statistics.

The records-looked-at column gives conservative minimum counts of specifically inspected records. A returned search snippet is not classified as a full-text reading. Where an indexed copy exposed the complete relevant OEIS text but the live page refused access, that limitation is recorded separately.

This is a consolidated log of the principal reproducible searches. It is not a complete machine-exported transcript of every query variation.

### **OEIS and numerical fingerprints**

| # | Source | Exact query as run / retrieval target | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 1 | OEIS | `https://oeis.org/A328151` | Access blocked | 0 live | — |
| 2 | OEIS | `https://oeis.org/A093195` and `https://oeis.org/A006339` | Access restricted | 2 via alternative retrieval | F7, F8 |
| 3 | Web / OEIS | `"A328151" "Schoenfield"` | NR | ≥1 | F6 |
| 4 | Web / OEIS | `site:oeis.org/A328151 "Conjecture" "Schoenfield"` | NR | ≥1 | F6 |
| 5 | OEIS internal format | `/A093195/internal`, `/A006339/internal` | 2 | 2 | F7, F8 |
| 6 | OEIS history and draft retrieval | A328151 history and draft endpoints | Access blocked | 0 | Unresolved |
| 7 | OEIS numerical search | `0,2,5,50,65,1250,325` | Access blocked | 0 | Unresolved |
| 8 | OEIS numerical search | `2,5,50,65,1250,325` | Access blocked | 0 | Unresolved |
| 9 | OEIS numerical search | `50,65,1250,325,31250,1105,8450` | Access blocked | 0 | Unresolved |
| 10 | OEIS differences search | `2,3,45,15,1185,-925` | Access blocked | 0 | Unresolved |
| 11 | Plain web, numbers only | `"0, 2, 5, 50, 65, 1250, 325"` | NR | ≥1 | F6 |
| 12 | Plain web, numbers only | `"50, 65, 1250, 325, 31250, 1105, 8450"` | NR | ≥1 | ****F4**** |
| 13 | Plain web, differences | `"2, 3, 45, 15, 1185, -925"` | NR | 0 relevant | None |
| 14 | OEIS, A328151 cross-references | A018782, A063725, A093195, A374159, A374160, A374161 | Partial access | ≥4 | F7, F9 |
| 15 | OEIS, A093195 cross-references | A025441, A025302–A025311, A016032, A000446, A124980, A002144 | Partial access | ≥10 | F5, F7 |
| 16 | OEIS, A006339 cross-references and links | A046112, A046080; Chandler table; MathWorld links | ≥4 | ≥4 | F8, F10 |
| 17 | Web / OEIS | `site:oeis.org/A025441 "a(2n)"` | NR | ≥2 | F5 |
| 18 | Web / OEIS | `site:oeis.org/selfsimilar.html "A025441" "Every Second Term"` | NR | 1 | F5 |
| 19 | Web / OEIS | `site:oeis.org/A025441 "equidistant" "Gilleland"` | NR | 1 | F5 |
| 20 | Web / OEIS | `site:oeis.org/A063725 "A025441"` | NR | 1 | ****F9**** |
| 21 | OEIS | `https://oeis.org/A143259/internal` | 1 | 1 | F9 |
| 22 | Web / OEIS | `site:oeis.org/A016032 "A093195" "A006339"` | NR | ≥1 | Related sequences |
| 23 | Web / OEIS | `site:oeis.org/A004018 "a(2n)"` | NR | ≥1 | F5 |
| 24 | Web / OEIS | `site:oeis.org/A000161 "a(2n)"` | NR | ≥1 | F5 |
| 25 | Sequence Machine | `https://sequencedb.net/s/A328151` | 1 | 1, JS restriction | Numerical duplicate only |

### **Mathematical literature and citation indexes**

| # | Source | Exact query as run / retrieval target | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 26 | zbMATH Open | `https://zbmath.org/?q=%22A328151%22` | Access restricted | 0 | None verified |
| 27 | zbMATH / indexed web | A328151, sums of two squares, representation multiplicity | NR | ≥1 snippet | None exact |
| 28 | arXiv, all years | `https://arxiv.org/search/?query=%22A328151%22&searchtype=all` | 0 | 0 | None |
| 29 | arXiv, recent literature | Sums of two squares and representation counts, 29 Nov 2024–29 Nov 2026 | NR | ≥2 abstracts/snippets | Related only |
| 30 | Google Scholar | A328151; least integer with prescribed two-square representations | Access restricted | 0 native | None verified |
| 31 | Full-text web index | `"sum of two squares" "2n" "bijection" representations` | NR | ≥1 | F3 |
| 32 | Full-text web index | `"sum of two squares" "same number" "twice"` | NR | ≥2 | F2, F3 |
| 33 | Full-text web index | `"sum of two squares" "r(2n)" "r(n)"` | NR | ≥2 | F11, F12 |
| 34 | Full-text web index | `"sum of two squares" "r(2n)" "r(n)" OR "same number of representations"` | NR | ≥2 | F11, F12 |
| 35 | Full-text web index | `"r_2(2n)" "r_2(n)" sum squares` | NR | ≥1 | F3, F13 |
| 36 | Full-text web index | `"number of representations" "two squares" "2n" Jacobi` | NR | ≥2 | F1, F13 |
| 37 | Spectral literature | `"square" "smallest eigenvalue" "multiplicity" "sum of two squares"` | NR | ≥1 | F4 |
| 38 | Spectral literature | `"square" "least eigenvalue" "multiplicity" Dirichlet sums squares` | NR | ≥1 | F4 |
| 39 | Spectral literature | `"A328151" "eigenvalue"` | NR | 0 independent exact | None |
| 40 | Historical German literature | `Kronecker Über quadratische Formen von negativer Determinante 251 l m 2n` | NR | ≥2 | ****F2**** |
| 41 | Citation chasing | `Jacobi two square theorem Hirschhorn citations Dujella number theory r(2n)` | NR | ≥4 | F1, F3, F13 |
| 42 | Citation chasing | `D R Heath Brown Linear Relations Amongst Sums of Two Squares publication` | NR | ≥2 | F12 |
| 43 | OpenAlex | A328151, two-square representation counts | API access restricted | 0 native | None verified |
| 44 | Crossref | A328151 | API access restricted | 0 native | None verified |
| 45 | Citation chasing | Hirschhorn 1999, references and later related works | ≥3 | ≥3 | F1, F14 |
| 46 | Multilingual full-text searches | German, French, Italian and Russian vocabulary from §1 | NR | ≥3 | F2, F4 |

Rows 27, 29, 30, 43–46 summarize search families where the complete exact query transcript was not retained. They should not be mistaken for fully reproducible individual queries.

### **Forums, repositories and specialist resources**

| # | Source | Exact query as run / retrieval target | Records returned | Records looked at | Relevant found |
| --- | --- | --- | --- | --- | --- |
| 47 | Mathematics Stack Exchange | `"sum of two squares" "doubling" representations site:math.stackexchange.com` | NR | ≥1 | No exact conjecture proof |
| 48 | Mathematics Stack Exchange | `"r_2(2n)" site:math.stackexchange.com` | NR | ≥1 | Related only |
| 49 | MathOverflow | `"sums of two squares" "same number" representations site:mathoverflow.net` | NR | ≥1 | F15 |
| 50 | SeqFan | `site:list.seqfan.eu "A328151"` | NR | 0 relevant | None verified |
| 51 | Wikipedia | Sum of two squares; Jacobi representation formula; Pythagorean triples | NR | ≥1 | Classical background |
| 52 | MathWorld | Sum of Squares Function; Pythagorean Triple; Circle Lattice Points | 3 | 3 | F10 |
| 53 | Erdős Problems | A328151; sum of two squares | Partial access | ≥2 snippets | No corresponding named problem |
| 54 | GitHub | `site:github.com "A328151" -iwasborninbali` | NR | 0 independent exact | None verified |
| 55 | Zenodo | `site:zenodo.org "A328151"` | NR | 0 independent exact | None verified |
| 56 | Archive of Formal Proofs | `https://isa-afp.org/entries/Sum_Of_Squares_Count.html` | 1 | 1 | F13 |
| 57 | Archive of Formal Proofs | `https://isa-afp.org/browser_info/current/AFP/Sum_Of_Squares_Count/document.pdf` | 1 | 1 | F13 |
| 58 | AI-generated mathematical results collections | A328151; Schoenfield; two-square representation identities | NR | 0 independent exact | None verified |
| 59 | OEIS number-sequence database | `A016032 A025441 twice sum two squares OEIS` | NR | ≥3 | F5, F7 |

Lab-authored results and third-party mirrors of lab-authored material appeared among some search results. They were excluded from the evidence. No account was accessed and no submission or communication was made.

## **3. Findings**

### **F1. Jacobi's two-square theorem — the classical result from which the claim follows**

Established theorem

****Bibliographic record:**** Michael D. Hirschhorn, “Partial Fractions and Four Classical Theorems of Number Theory,” **American Mathematical Monthly**, ****107**** (2000), 260–264.

****Opened source:**** [Author-hosted full-text paper](https://web.maths.unsw.edu.au/~mikeh/webpapers/paper72.pdf).

****Exact location:**** First page, theorem attributed to Jacobi, followed by its proof.

****Quotation/formula:****

> Theorem (Jacobi, 1828).

$$
r_2(n)=4(d_{1,4}(n)-d_{3,4}(n)).
$$

Here $d_{j,4}(n)$ counts the divisors of $n$ congruent to $j$ modulo 4.

****How found:**** Rows 36, 41 and 45.

****Status:**** `read in full text` — the theorem was also checked against the rendered PDF page.

****Relation to claim:**** A stronger representation-count theorem from which both identities follow.

All odd divisors of $2N$ are exactly the odd divisors of $N$. Consequently,

$$
R(2N)=R(N).
$$

Moreover,

$$
R(N)=8D(N)+4[N=\text{square}]
+4[N=2\,\text{square}].
$$

Doubling interchanges the two exceptional classes, so their combined contribution is unchanged. Therefore

$$
\boxed{D(2N)=D(N)\quad(N\geq1).}
$$

This is stronger than the lab's key step, which only requires $N=m^2$.

****First public date:**** 1828, according to Hirschhorn's historical attribution; the consulted proof was published in 2000. Jacobi's original 1828 text was not independently inspected. ![](https://www.google.com/s2/favicons?domain=https://web.maths.unsw.edu.au&sz=32)web.maths.unsw.edu.au+1

### **F2. Leopold Kronecker explicitly used the proposed transformation in 1875**

Historical prior art

****Bibliographic record:**** Leopold Kronecker, “Über quadratische Formen von negativer Determinante,” **Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin**, 1875, pp. 223–286. Reprinted in **Leopold Kronecker's Werke**.

****Opened source:**** [ETH-Bibliothek digitization, e-rara](https://www.e-rara.ch/download/pdf/5763637.pdf).

****Exact location:**** Collected works, printed p. 251, final paragraph.

****Quotation:**** The operative formula appears explicitly as

$$
2n=(l+m)^2+(l-m)^2.
$$

Kronecker explains that a representation of an odd integer $n=l^2+m^2$ corresponds to this representation of $2n$.

****How found:**** Row 40, through the German quadratic-forms vocabulary.

****Status:**** `read in full text` — the original German printed page was visually inspected.

****Relation to claim:**** Earlier appearance of the precise transformation underlying the proposed proof. Kronecker discusses odd $n$ in this passage, rather than the complete modern statement about strictly positive, unequal pairs.

The passage also identifies four times the excess of divisors congruent to 1 modulo 4 over divisors congruent to 3 modulo 4 as the total number of two-square representations.

This is particularly significant because the lab's proposed bijection is not simply an analogous construction: it is the same sum-and-difference transformation.

****First public date:**** 1875, verified from the original publication information reproduced in the digitization. ![](https://www.google.com/s2/favicons?domain=https://www.e-rara.ch&sz=32)e-rara.ch+1

### **F3. Andrej Dujella gives an explicit modern proof of the doubling bijection before the conjecture**

Direct proof of key mechanism

****Bibliographic record:**** Andrej Dujella, **Number Theory**, Školska knjiga, Zagreb, 2021.

****Opened source:**** [Author-hosted Section 5.1](https://web.math.pmf.unizg.hr/~duje/pdf/section5-1.pdf).

****Exact location:**** Section 5.1, Example 5.1, printed p. 109.

****Statement:****

$$
r_2(2n)=r_2(n).
$$

The proof uses the transformation

$$
(x,y)\longmapsto(x+y,x-y)
$$

and its inverse, obtained by halving the sum and difference.

****How found:**** Rows 31–35 and 41.

****Status:**** `read in full text` — including the rendered textbook page.

****Relation to claim:**** The same bijective mechanism, stated for the general signed representation-count function and all positive integers.

Dujella counts signed and ordered integer representations, whereas the lab counts strictly positive unequal representations. The adaptation consists of ordering the coordinates and observing that the exceptional axis and diagonal representations correspond to each other.

In particular, the transformation restricts to

$$
(u,v)\longmapsto(v-u,v+u),
\qquad 0<u<v,
$$

which is exactly the bijection required by the claim.

****First public date:**** The verified English edition is from 2021, before Schoenfield's conjecture of January 2022. An earlier Croatian edition exists, but the corresponding passage in that edition was not inspected. ![](https://www.google.com/s2/favicons?domain=https://web.math.pmf.unizg.hr&sz=32)Textbook+1

****Assessment:**** This is the most suitable modern textbook reference for the central proof technique.

### **F4. The sequence itself appeared in Italian spectral theory in March 1997**

Independent numerical prior art

****Bibliographic record:**** Gianni Gilardi, **Spazi di Hilbert, serie di Fourier e applicazioni alle equazioni alle derivate parziali** [Hilbert spaces, Fourier series and applications to partial differential equations], Almo Collegio Borromeo, March 1997.

****Opened source:**** [Author-hosted university PDF](https://mate.unipv.it/gilardi/WEBGG/PSPDF/borromeo.pdf).

****Exact location:**** Example 6.4, printed pp. 35–36, concerning the Dirichlet eigenvalue problem on a square.

****Numerical quotation from the relevant passage:****

> 50, 65, 1250, 325, 31250, 1105, 8450

****How found:**** Row 12, the numbers-only fingerprint search, followed by inspection of the original PDF.

****Status:**** `read in full text` — the relevant pages and original document date were visually checked.

****Relation to claim:**** The same underlying extremal sequence, under a different mathematical interpretation; not an explicit proof of Schoenfield's identities.

For the Dirichlet Laplacian on the square $(0,\pi)^2$, the eigenfunctions are proportional to

$$
\sin(px)\sin(qy),\qquad p,q\geq1,
$$

with eigenvalues

$$
\lambda_{p,q}=p^2+q^2.
$$

Distinct ordered pairs give linearly independent eigenfunctions. Consequently, the multiplicity of the eigenvalue $N$ is precisely $P(N)$, and A328151(n), for $n\geq1$, is the smallest eigenvalue having multiplicity exactly $n$.

### **Numerical comparison**

| Multiplicity | Gilardi (1997) | A328151 |
| --- | --- | --- |
| 1 | 2 | 2 |
| 2 | 5 | 5 |
| 3 | 50 | 50 |
| 4 | 65 | 65 |
| 5 | 1250 | 1250 |
| 6 | 325 | 325 |
| 7 | 31250 | 31250 |
| 8 | 1105 | 1105 |
| 9 | 8450 | 8450 |

All nine values agree. The artificial zero term of A328151 has no Dirichlet-eigenvalue counterpart.

****First public date:**** The document is explicitly dated March 1997. Its first online posting date has not been determined.

![](https://www.google.com/s2/favicons?domain=https://mate.unipv.it&sz=32)mate.unipv.it+2

****Assessment:**** This is the most substantial discovery concerning the sequence itself. It predates the creation of A328151 in October 2019 by more than 22 years and demonstrates the value of searching numerical fingerprints without mathematical keywords.

### **F5. The stronger identity is already recognized in the OEIS ecosystem**

****Bibliographic records:****

- David W. Wilson, OEIS A025441, **Number of partitions of n into 2 distinct nonzero squares**.
- Michael Gilleland, **Some Self-Similar Integer Sequences**, OEIS-hosted article.
- Charles R. Greathouse IV, contribution to A025441, 10 June 2016.
- Charles L. Hohn, contribution to A025441, 2 January 2026.

****Sources inspected:**** A025441 and the OEIS-hosted article at `oeis.org/selfsimilar.html`, through complete relevant indexed text. Reopening their live pages encountered access restrictions.

****Exact locations:****

1. Gilleland's section **Every Second Term**, listing A025441.
2. A025441, PROG section, Greathouse's factorization-based PARI implementation.
3. A025441, COMMENTS section, Hohn's arithmetic-mean interpretation.

****Quotation:****

> Or number of ways n is arithmetically equidistant from two squares

— Charles L. Hohn, 2 January 2026.

****How found:**** Rows 15 and 17–19.

****Status:**** `read in full text` for the relevant indexed entry text and Gilleland section; direct live-page access remained restricted.

****Relation to claim:**** The stronger identity, in equivalent formulations.

Gilleland lists A025441 among sequences whose even-indexed subsequence reproduces the original sequence. In modern notation, this is precisely

$$
A025441(2N)=A025441(N).
$$

His article describes the pattern as arising from sequence mining and does not provide a proof for A025441 in the inspected passage.

Greathouse's 2016 program evaluates $D(N)$ using the prime factorization and the valuation at 2. Simplifying its exceptional square corrections shows that the result is independent of the exponent of 2. Thus it already encodes the stronger identity.

Hohn's 2026 comment identifies $D(N)$ with the number of ways $N$ is the arithmetic mean of two distinct positive squares. That number is $D(2N)$.

****First public dates:****

| Component | Verified date |
| --- | --- |
| Gilleland's self-similarity observation | Undetermined |
| Greathouse's algorithm | 10 June 2016 |
| Hohn's equivalent interpretation | 2 January 2026 |

The Gilleland article cites a reprint from 2000, but that does not establish its own publication date.

![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)oeis.org+2

****Assessment:**** The key step is not merely recoverable from external classical number theory. It is already represented in the OEIS's own related material.

### **F6. A328151 itself contains the conjecture and its central parity classification**

****Bibliographic record:**** Felix Fröhlich, OEIS A328151, created 5 October 2019; contributions by Jon E. Schoenfield, 23 January 2022, and Chai Wah Wu, 28 June 2024.

****Source:**** A328151, supplied in the claim sheet and inspected through its indexed entry text. Direct live-page retrieval was blocked.

****Exact locations:**** FORMULA, COMMENTS, PROG and EXTENSIONS.

****Relevant statements:****

Schoenfield's conjecture is the pair of identities under examination.

Wu's 2024 comment states the necessary and sufficient condition that the minimizing integer is twice a square when the representation count is odd.

****How found:**** Rows 1, 3, 4 and 11.

****Status:**** `read in full text` for the indexed entry; live history and pending draft not opened.

****Relation to claim:**** Same statement as a conjecture; one essential component already explicitly established in the entry.

The indexed entry still labels the identities as a conjecture. Its latest displayed modification date was 7 September 2026. It includes a prime-factorization algorithm for the counting function and a search restricted to twice-squares when the target multiplicity is odd.

****First public dates:**** 5 October 2019 for the sequence; 23 January 2022 for the conjecture; 28 June 2024 for the parity observation.

![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+1

No independently verified proof link was visible in the inspected version.

### **F7. A093195 already gives the minimization required for the even-index identity**

****Bibliographic record:**** Lekraj Beedassy, OEIS A093195, 22 April 2004; algorithmic contributions by Ant King, December 2009 and May 2010.

****Opened source:**** [OEIS A093195, internal format](https://oeis.org/A093195/internal).

****Exact location:**** Definition and COMMENTS/FORMULA sections.

****Relevant formula:****

$$
A093195(k)=
\min\{A018782(2k),A018782(2k+1)\}.
$$

The algorithm constructs the least suitable integer using products of powers of primes congruent to 1 modulo 4.

****How found:**** Rows 2, 5, 14 and 15.

****Status:**** `read in full text` for the retrieved internal entry; subsequent reopening was access-restricted.

****Relation to claim:**** Supplies the exact even-index minimization.

In particular, the least integer with exactly $k$ distinct positive unequal two-square representations is odd. It therefore has no diagonal representation, and its ordered positive representation count is $2k$.

The converse inequality follows immediately because any integer counted by A328151 at index $2k$ must have exactly $k$ distinct unequal representations.

****First public date:**** Entry created 22 April 2004. The inspected constructive algorithm was contributed in 2009–2010.

![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+1

### **F8. A006339 and its shifted counterpart already encode the odd-index minimization**

****Bibliographic record:**** David W. Wilson, OEIS A006339, **Least hypotenuse of n distinct Pythagorean triangles**. Albert H. Mao, algorithm contributed 6 January 2012. Ray Chandler, extended numerical table.

****Opened sources:****

[OEIS A006339, internal format](https://oeis.org/A006339/internal)

[Chandler's numerical table](https://oeis.org/A006339/b006339.txt)

****Exact location:**** Definition, MATHEMATICA and CROSSREFS sections.

****Quotation:****

> Least hypotenuse of n distinct Pythagorean triangles.

****How found:**** Rows 2, 5 and 16.

****Status:**** `read in full text` for the retrieved entry and table.

****Relation to claim:**** Exact component of the odd-index identity.

A006339 counts all distinct integer right triangles, not merely primitive triangles. It begins at index 0 with value 1.

The related entry A046112 is identified as the same sequence with a different offset.

The hypotenuse $m$ has exactly $D(m^2)$ distinct integer right triangles. Equality of the two legs is impossible for a nondegenerate integer right triangle.

By the doubling identity,

$$
D(2m^2)=D(m^2),
$$

and the number $2m^2$ has one additional diagonal representation. Hence minimizing the odd representation count is equivalent to minimizing $m$ over the hypotenuses already enumerated in A006339.

****First public date:**** Original entry date not independently established. The inspected minimization algorithm dates to 6 January 2012.

![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+3

### **F9. Related OEIS formulas from December 2025 imply the claim directly**

Already in related OEIS formulas

****Bibliographic records:****

- N. J. A. Sloane, OEIS A063725, created 23 August 2001.
- Charles R. Greathouse IV, contribution of 18 May 2016.
- Ridouane Oudra, formulas contributed 8 December 2025.
- Michael Somos, OEIS A143259, created 2 August 2008.

****Opened/inspected sources:**** A063725 indexed entry; [A143259 internal format](https://oeis.org/A143259/internal).

****Exact location:**** A063725, FORMULA section, Oudra's dated block; A143259, definition.

****Quotation/formulas:****

$$
A063725(n)=2A025441(n)+A379480(n),
$$

$$
A063725(2n)=A063725(n)+A143259(n).
$$

A143259 is 1 on nonzero squares, −1 on twice nonzero squares, and 0 otherwise.

****How found:**** Rows 14, 20 and 21.

****Status:**** `read in full text` for the indexed formula block and the opened internal definition of A143259.

****Relation to claim:**** A general representation-count recurrence covering the key step and the parity correction.

For a positive integer $m$, set $n=m^2$. The second formula gives

$$
P(2m^2)=P(m^2)+1.
$$

Since $m^2$ cannot be twice a square,

$$
P(m^2)=2D(m^2),
$$

whereas

$$
P(2m^2)=2D(2m^2)+1.
$$

Subtracting yields precisely the lab's key step.

The earlier factorization program contributed in May 2016 gives another route to the same result.

****First public date:**** 18 May 2016 for the earlier algorithm; 8 December 2025 for the explicit doubling recurrence.

![](https://www.google.com/s2/favicons?domain=https://oeis.org&sz=32)OEIS+1

****Assessment:**** Even without the historical literature, the conjecture can now be discharged by a short deduction using formulas published in its related OEIS entries.

### **F10. The hypotenuse-count formula in MathWorld**

****Bibliographic record:**** Eric W. Weisstein, “Pythagorean Triple,” **MathWorld—A Wolfram Web Resource**.

****Opened source:**** [Pythagorean Triple](https://mathworld.wolfram.com/PythagoreanTriple.html).

****Exact location:**** Equations (30)–(32).

****Relevant formula:****

$$
H(s)=\frac{r_2(s^2)-4}{8}.
$$

The article also gives the formula in terms of exponents of primes congruent to 1 modulo 4:

$$
H(s)=
\frac{\prod_i(2b_i+1)-1}{2}.
$$

****How found:**** Row 16, followed by row 52.

****Status:**** `read in full text`.

****Relation to claim:**** Exact enumeration of the primitive and nonprimitive triangles used in A006339.

The article explicitly lists A006339 and its initial hypotenuses. It also notes an erroneous restriction in A. H. Beiler's 1966 book, where the formula was described as counting nonprimitive solutions only.

This correction matters when comparing definitions, but it does not contradict the present claim.

****First public date:**** Exact date of the MathWorld formula not established. Beiler's related source dates to 1966 but was not opened.

![](https://www.google.com/s2/favicons?domain=https://mathworld.wolfram.com&sz=32)mathworld.wolfram.com

### **F11. The doubling identity as a published textbook exercise**

****Bibliographic record:**** Yves Hellegouarch, **Invitation to the Mathematics of Fermat-Wiles**, translated by Leila Schneps, Academic Press, 2002.

****Opened source:**** [Full-text book, University of California, Berkeley mirror](https://math.berkeley.edu/~avizeff/Fermat/Hellegouarch-Schneps.pdf).

****Exact location:**** Exercise 5.6(a), immediately preceding printed p. 317; related representation formula in Theorem 1.6.4.

****Statement:****

$$
r(2n)=r(n).
$$

****How found:**** Rows 33–34.

****Status:**** `read in full text` for the relevant exercise and representation theorem.

****Relation to claim:**** Explicit earlier statement of the general signed-representation identity.

The exercise is further evidence that the underlying result was standard material well before the 2022 conjecture. It is not a published statement of the OEIS minimization identities.

****First public date:**** English edition, 2002. The corresponding passage in the earlier French edition was not inspected.

![](https://www.google.com/s2/favicons?domain=https://math.berkeley.edu&sz=32)math.berkeley.edu+1

### **F12. The doubling identity is used without proof in research literature from 2004**

****Bibliographic record:**** D. R. Heath-Brown, “Linear Relations Amongst Sums of Two Squares,” in Miles Reid and Alexei Skorobogatov (eds.), **Number Theory and Algebraic Geometry**, Cambridge University Press, 2004, pp. 133–176.

****Opened sources:**** [Cambridge University Press publication record](https://www.cambridge.org/core/books/abs/number-theory-and-algebraic-geometry/linear-relations-amongst-sums-of-two-squares/6245686FDB947DCA5CB579B62DD73C71) and the Oxford repository full-text copy.

****Exact location:**** Introduction, manuscript p. 3, preceding the reduction to odd starting terms of arithmetic progressions.

****Quotation:****

> Since $r(2n)=r(n)$ we see that

****How found:**** Rows 33–34 and 42.

****Status:**** `read in full text` for the relevant passage. The PDF screenshot retrieval was blocked, but the mathematical text was available.

****Relation to claim:**** Explicit use of the general doubling identity as an established fact.

The paper's subject is the frequency of arithmetic progressions of sums of two squares, not the least integer with a prescribed number of representations.

****First public date:**** Verified print publication in 2004. The Cambridge electronic publication is dated 4 August 2010; an earlier manuscript circulation date is possible.

![](https://www.google.com/s2/favicons?domain=https://ora.ox.ac.uk&sz=32)ora.ox.ac.uk+1

### **F13. A machine-checked general theorem exists in the Archive of Formal Proofs**

****Bibliographic record:**** Manuel Eberl, “The Sum-of-Squares Function and Jacobi's Two-Square Theorem,” **Archive of Formal Proofs**, 26 November 2024.

****Opened sources:****

[AFP entry and publication information](https://isa-afp.org/entries/Sum_Of_Squares_Count.html)

[Formal development, PDF](https://isa-afp.org/browser_info/current/AFP/Sum_Of_Squares_Count/document.pdf)

****Exact locations:**** Section 1.4.3, pp. 32–33 of the retrieved version; formal statements `count_pos_sos_2_eq`, `count_sos_times_prime_power`, and `count_sos_2_double`.

****Quotation:****

> `count_sos 2 (2 * n) = count_sos 2 n`

****How found:**** Rows 35, 36, 41, 56 and 57.

****Status:**** `read in full text` for the formal statements and their proofs.

****Relation to claim:**** Machine-checked general doubling identity together with the exact correction required for positive ordered representations.

The formal development includes

$$
P(N)=d_{1,4}(N)-d_{3,4}(N)
-[N=\text{square}].
$$

These results are sufficient to prove both of Schoenfield's identities.

****First public date:**** 26 November 2024, according to the AFP entry. The retrieved PDF version is dated 26 October 2026.

![](https://www.google.com/s2/favicons?domain=https://isa-afp.org&sz=32)Archive of Formal Proofs+2

****Recent-work qualification:**** The original entry appeared three days before the beginning of the requested 24-month window, although the retrieved version is dated within that window. I did not establish that the 2026 version added new mathematical results relevant to A328151.

### **F14. Other published proofs of the classical representation theorem**

****Bibliographic record:**** Michael D. Hirschhorn, “Jacobi's Two-Square Theorem and Related Identities,” **The Ramanujan Journal**, ****3**** (1999), 153–158.

****Opened source:**** [Full-text copy](https://studyres.com/doc/1393107/jacobi-s-two-square-theorem-and-related-identities).

****Exact location:**** Opening statement of Jacobi's theorem and subsequent proof.

****Statement:**** The total number of signed, ordered representations of a positive integer as a sum of two squares is four times the excess of its divisors congruent to 1 modulo 4 over those congruent to 3 modulo 4.

****How found:**** Rows 36, 41 and 45.

****Status:**** `read in full text`.

****Relation to claim:**** Another proof of the stronger classical formula.

Its references identify earlier proof treatments and standard number-theory literature. These were followed selectively, but the entire backward and forward citation graph was not exhausted.

****First public date:**** 1999.

![](https://www.google.com/s2/favicons?domain=https://studyres.com&sz=32)studyres.com+1

An earlier article by Hirschhorn, “A Simple Proof of Jacobi's Two-Square Theorem” (1985), was also identified. Its complete proof was not independently read, so it is classified as `known from a citation`, rather than credited here as an inspected proof.

### **F15. Mathematical forum discussions of representation-count conventions**

****Bibliographic record:**** K. Kanakoglou, MathOverflow discussion concerning integers with a unique two-square representation, 21 January 2019.

****Source:**** MathOverflow discussion inspected in the search.

****Exact location:**** Discussion of the representation-count formula attributed to MathWorld.

****Relevant formula:****

$$
\frac{r_2(n)}4-[n=\text{square}].
$$

****How found:**** Row 49.

****Status:**** `read in full text` for the relevant discussion.

****Relation to claim:**** Related only; useful primarily for distinguishing counting conventions.

The expression above counts ordered positive representations. For example, it produces two representations of 5, rather than one unordered representation. A separate adjustment is needed for unequal unordered representations.

No complete independent proof of Schoenfield's identities was located in the inspected forum material.

****First public date:**** 21 January 2019.

![](https://www.google.com/s2/favicons?domain=https://mathoverflow.net&sz=32)MathOverflow+1

## **4. Mathematical verification of the claim**

This section is an independent deduction from the cited prior art, not a purported quotation from an earlier publication.

It is included to establish exactly how much additional mathematics the proposed OEIS proof contains.

### **4.1. The stronger lemma**

****Proposition.**** For every positive integer $N$,

$$
\boxed{D(2N)=D(N).}
$$

****Proof.**** Given a representation

$$
N=u^2+v^2,\qquad 0<u<v,
$$

define

$$
x=v-u,\qquad y=v+u.
$$

Then $0<x<y$, and

$$
x^2+y^2=2(u^2+v^2)=2N.
$$

Conversely, if

$$
2N=x^2+y^2,\qquad 0<x<y,
$$

then $x$ and $y$ have the same parity. Therefore

$$
u=\frac{y-x}{2},\qquad
v=\frac{y+x}{2}
$$

are positive integers with $u<v$, and

$$
u^2+v^2=N.
$$

These maps are mutually inverse. ∎

### **Example: hypotenuse 5**

![](data:image/svg+xml;charset=utf-8,%3Csvg%20font-family%3D%22-apple-system-body%2C%20ui-sans-serif%2C%20-apple-system%2C%20system-ui%2C%20%26quot%3BSegoe%20UI%26quot%3B%2C%20Helvetica%2C%20%26quot%3BApple%20Color%20Emoji%26quot%3B%2C%20Arial%2C%20sans-serif%2C%20%26quot%3BSegoe%20UI%20Emoji%26quot%3B%2C%20%26quot%3BSegoe%20UI%20Symbol%26quot%3B%22%20font-weight%3D%22400%22%20data-d-component%3D%22svg%22%20fill%3D%22currentColor%22%20style%3D%22color%3Argb(13%2C%2013%2C%2013)%22%20viewBox%3D%220%200%20340%20187%22%20width%3D%22100%25%22%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%3E%3Cg%20stroke%3D%22currentColor%22%20opacity%3D%22.17%22%20stroke-width%3D%22.7%22%3E%3Cline%20x1%3D%2234%22%20y1%3D%2224%22%20x2%3D%2234%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%22160%22%20x2%3D%22153%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%2224%22%20x2%3D%22206%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%22160%22%20x2%3D%22325%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2251%22%20y1%3D%2224%22%20x2%3D%2251%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%22143%22%20x2%3D%22153%22%20y2%3D%22143%22%2F%3E%3Cline%20x1%3D%22223%22%20y1%3D%2224%22%20x2%3D%22223%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%22143%22%20x2%3D%22325%22%20y2%3D%22143%22%2F%3E%3Cline%20x1%3D%2268%22%20y1%3D%2224%22%20x2%3D%2268%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%22126%22%20x2%3D%22153%22%20y2%3D%22126%22%2F%3E%3Cline%20x1%3D%22240%22%20y1%3D%2224%22%20x2%3D%22240%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%22126%22%20x2%3D%22325%22%20y2%3D%22126%22%2F%3E%3Cline%20x1%3D%2285%22%20y1%3D%2224%22%20x2%3D%2285%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%22109%22%20x2%3D%22153%22%20y2%3D%22109%22%2F%3E%3Cline%20x1%3D%22257%22%20y1%3D%2224%22%20x2%3D%22257%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%22109%22%20x2%3D%22325%22%20y2%3D%22109%22%2F%3E%3Cline%20x1%3D%22102%22%20y1%3D%2224%22%20x2%3D%22102%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%2292%22%20x2%3D%22153%22%20y2%3D%2292%22%2F%3E%3Cline%20x1%3D%22274%22%20y1%3D%2224%22%20x2%3D%22274%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%2292%22%20x2%3D%22325%22%20y2%3D%2292%22%2F%3E%3Cline%20x1%3D%22119%22%20y1%3D%2224%22%20x2%3D%22119%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%2275%22%20x2%3D%22153%22%20y2%3D%2275%22%2F%3E%3Cline%20x1%3D%22291%22%20y1%3D%2224%22%20x2%3D%22291%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%2275%22%20x2%3D%22325%22%20y2%3D%2275%22%2F%3E%3Cline%20x1%3D%22136%22%20y1%3D%2224%22%20x2%3D%22136%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%2258%22%20x2%3D%22153%22%20y2%3D%2258%22%2F%3E%3Cline%20x1%3D%22308%22%20y1%3D%2224%22%20x2%3D%22308%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%2258%22%20x2%3D%22325%22%20y2%3D%2258%22%2F%3E%3Cline%20x1%3D%22153%22%20y1%3D%2224%22%20x2%3D%22153%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%2234%22%20y1%3D%2241%22%20x2%3D%22153%22%20y2%3D%2241%22%2F%3E%3Cline%20x1%3D%22325%22%20y1%3D%2224%22%20x2%3D%22325%22%20y2%3D%22160%22%2F%3E%3Cline%20x1%3D%22206%22%20y1%3D%2241%22%20x2%3D%22325%22%20y2%3D%2241%22%2F%3E%3C%2Fg%3E%3Cg%20stroke%3D%22currentColor%22%20stroke-width%3D%221.2%22%3E%3Cpath%20d%3D%22M34%2022V160H155%22%20fill%3D%22none%22%2F%3E%3Cpath%20d%3D%22M206%2022V160H327%22%20fill%3D%22none%22%2F%3E%3C%2Fg%3E%3Cg%20stroke%3D%22%2364748b%22%20stroke-width%3D%221.1%22%20stroke-dasharray%3D%224%203%22%20fill%3D%22none%22%3E%3Cpath%20d%3D%22M34%2092H85V160%22%2F%3E%3Cpath%20d%3D%22M206%2041H223V160%22%2F%3E%3C%2Fg%3E%3Cpath%20d%3D%22M34%20160L85%2092%22%20stroke%3D%22%230d9488%22%20stroke-width%3D%222.7%22%2F%3E%3Cpath%20d%3D%22M206%20160L223%2041%22%20stroke%3D%22%230d9488%22%20stroke-width%3D%222.7%22%2F%3E%3Ccircle%20cx%3D%2285%22%20cy%3D%2292%22%20r%3D%224.3%22%20fill%3D%22%230d9488%22%2F%3E%3Ccircle%20cx%3D%22223%22%20cy%3D%2241%22%20r%3D%224.3%22%20fill%3D%22%230d9488%22%2F%3E%3Cg%20fill%3D%22currentColor%22%20font-size%3D%2211%22%3E%3Ctext%20x%3D%2292%22%20y%3D%2284%22%3E(3%2C4)%3C%2Ftext%3E%3Ctext%20x%3D%22232%22%20y%3D%2236%22%3E(1%2C7)%3C%2Ftext%3E%3Ctext%20x%3D%2281%22%20y%3D%22174%22%3E3%3C%2Ftext%3E%3Ctext%20x%3D%2219%22%20y%3D%2296%22%3E4%3C%2Ftext%3E%3Ctext%20x%3D%22219%22%20y%3D%22174%22%3E1%3C%2Ftext%3E%3Ctext%20x%3D%22191%22%20y%3D%2245%22%3E7%3C%2Ftext%3E%3Ctext%20x%3D%2291%22%20y%3D%2214%22%20text-anchor%3D%22middle%22%3EN%20%3D%2025%3C%2Ftext%3E%3Ctext%20x%3D%22264%22%20y%3D%2214%22%20text-anchor%3D%22middle%22%3E2N%20%3D%2050%3C%2Ftext%3E%3Ctext%20x%3D%22170%22%20y%3D%2296%22%20text-anchor%3D%22middle%22%20font-size%3D%2219%22%3E%E2%86%94%3C%2Ftext%3E%3C%2Fg%3E%3C%2Fsvg%3E)$3^2+4^2=25$$(4-3)^2+(4+3)^2=50$The transformation rotates a lattice vector and scales its length by √2, preserving the number of strictly positive unequal representations.

The mathematical mechanism is the one explicitly present in F2 and F3.

### **4.2. The even-index identity**

For positive $N$,

$$
P(N)=2D(N)+[N=2m^2\text{ for some }m\geq1].
$$

Let

$$
b_k=A093195(k)=\min\{N\geq1:D(N)=k\}.
$$

For $k\geq1$, $b_k$ must be odd: otherwise the doubling lemma gives

$$
D(b_k/2)=D(b_k)=k,
$$

contradicting minimality.

It follows that $b_k$ cannot be twice a square, and consequently

$$
P(b_k)=2k.
$$

Conversely, any $N$ satisfying $P(N)=2k$ has no diagonal representation and satisfies $D(N)=k$. Therefore $N\geq b_k$.

Thus

$$
\boxed{A328151(2k)=A093195(k),\quad k\geq1.}
$$

The exclusion of $k=0$ is appropriate because of the respective offsets and the definition of A328151(0).

### **4.3. The odd-index identity**

An integer has an odd number of ordered positive two-square representations if and only if it is twice a positive square.

For such an integer,

$$
P(2m^2)=2D(2m^2)+1
=2D(m^2)+1.
$$

The quantity $D(m^2)$ is precisely the number of distinct integer right triangles with hypotenuse $m$.

Since $2m^2$ is strictly increasing for positive $m$, minimizing over $m$ gives

$$
\boxed{
A328151(2k+1)=2A006339(k)^2,
\quad k\geq0.
}
$$

At $k=0$, A006339(0) = 1 and A328151(1) = 2, as required.

Existence for every index follows, for example, from Jacobi's formula applied to powers of 5: $D(5^{2k-1})=k$ for $k\geq1$, and $D((5^k)^2)=k$ for $k\geq0$.

### **4.4. Numerical comparison**

| $k$ | A093195(k) | A006339(k) | Predicted A328151(2k) | Predicted A328151(2k+1) |
| --- | --- | --- | --- | --- |
| 0 | — | 1 | 0, by definition | 2 |
| 1 | 5 | 5 | 5 | 50 |
| 2 | 65 | 25 | 65 | 1250 |
| 3 | 325 | 125 | 325 | 31250 |
| 4 | 1105 | 65 | 1105 | 8450 |
| 5 | 8125 | 3125 | 8125 | 19531250 |
| 6 | 5525 | 15625 | 5525 | 488281250 |
| 7 | 105625 | 325 | 105625 | 211250 |
| 8 | 27625 | 390625 | 27625 | 305175781250 |

These values agree with the inspected A328151 entry and with the historical numerical data in F4 wherever those data overlap.

****No counterexample exists to the claim as stated****, because the general bijective proof is valid, not merely because the numerical comparisons agree.

## **5. Answers to Q1–Q5**

### **Q1. Is the statement, or a stronger one, already established?**

High confidence

****Yes.****

The stronger equality

$$
D(2N)=D(N)
$$

follows immediately from Jacobi's two-square theorem, historically attributed to 1828.

The sum-and-difference transformation appears explicitly in Kronecker's 1875 paper. A general representation-count bijection is explicitly proved in Dujella's 2021 textbook, before the date of Schoenfield's conjecture.

I did not locate an independent earlier source that explicitly states and proves both OEIS minimization identities together.

****Supporting findings:**** F1, F2, F3, F11, F12, F14.

### **Q2. Is the statement already in the OEIS?**

High confidence — published related content

****Yes, in substance; not conclusively as an explicit completed proof in A328151.****

The two identities are already stated as Schoenfield's conjecture in A328151. The stronger doubling invariance is recognized in Gilleland's OEIS-hosted self-similarity article and encoded in the earlier A025441 algorithm.

The December 2025 recurrence in A063725 directly supplies the required relation. The definitions and minimization procedures in A093195 and A006339 complete the deduction.

A046112 is a shifted version of the hypotenuse sequence, not a new independent version of the conjecture.

The live history and pending draft of A328151 could not be verified. Confidence concerning the absence of an already-pending proof is therefore ****low****.

****Supporting findings:**** F5–F9.

### **Q3. Is the statement contradicted anywhere?**

High confidence

****No contradiction to the stated mathematical claim was found.****

The numerical values in Gilardi's 1997 text agree exactly with A328151 for the first nine positive multiplicities.

The potentially misleading discrepancies concern definitions:

| Convention | Consequence |
| --- | --- |
| Allowing zero coordinates | Introduces axis representations at squares |
| Allowing equal coordinates | Introduces diagonal representations at twice-squares |
| Distinguishing order | Doubles each unequal positive representation |
| Counting signs | Normally multiplies the ordered positive count by four |
| Counting primitive triangles only | Changes the hypotenuse sequence |
| Omitting index zero | Shifts A006339-type sequences |

MathWorld documents a correction to Beiler's hypotenuse-count formula concerning primitive versus nonprimitive triangles. This does not invalidate either conjectured identity.

****Supporting findings:**** F1, F4, F8, F10, F15, and the proof in §4.

### **Q4. Is the object known under another name or in another field?**

High confidence

****Yes. The same extremal sequence is a spectral-theoretic object.****

A328151(n), for $n\geq1$, is the smallest Dirichlet Laplacian eigenvalue of the square $(0,\pi)^2$ whose eigenspace has dimension exactly $n$.

Gilardi independently recorded its first nine values in March 1997.

The other equivalent languages are:

- Representation counts for the binary quadratic form $x^2+y^2$.
- Gaussian-integer norms and multiplication by $1+i$.
- Square-lattice points modulo sign changes and coordinate interchange.
- The square-lattice theta series.
- Arithmetic means of two distinct positive squares.
- Pythagorean hypotenuse multiplicity.

Repeating the prior-art search in those vocabularies produced the historical and modern proof sources described above.

I did not find a spectral-theory publication explicitly expressing both minimization identities in terms of the two auxiliary sequences.

****Supporting findings:**** F1–F5, F10–F14.

### **Q5. Is someone working on it now?**

Medium-to-low confidence

****No independent current project explicitly targeting Schoenfield's conjecture was identified.****

Relevant recent material does exist:

| Date | Development |
| --- | --- |
| 26 November 2024 | Eberl's formalization of the general two-square representation theorem and doubling identity |
| 8 December 2025 | Oudra's explicit doubling recurrence in A063725 |
| 2 January 2026 | Hohn's arithmetic-mean interpretation in A025441 |
| 2026 | Further numerical extensions to A328151 |

The December 2025 and January 2026 OEIS contributions fall squarely inside the requested recent-work window.

The targeted arXiv search for A328151 returned no records. Searches of public repositories, Zenodo, forums and AI-mathematics collections did not produce an independent exact proof of the two conjectured identities.

Nevertheless, repository indexing, unpublished work, recent talks and pending OEIS drafts were not exhaustively accessible.

****Supporting findings:**** F5, F6, F9, F13; search-log rows 28–29 and 47–58.

## **6. Verdict**

Final classification

# **follows**

Both identities are immediate consequences of classical two-square representation theory.

Mathematical correctness

****Established****

Novelty of the key bijection

****Not novel****

Earlier exact combined formulation

****Not independently located****

Earlier numerical appearance

****March 1997****

Pending OEIS proof status

****Unverified****

The appropriate classification is `follows`, rather than `not-found` or `known-missing`, because Jacobi's classical theorem, the explicitly documented sum-and-difference transformation, and existing OEIS formulas establish the full mathematical substance of the claim. The exact combined minimization identities were not independently located in a prior proof, but their deduction is elementary. The independent appearance of the sequence in Gilardi's 1997 spectral-theory notes further removes any basis for claiming novelty of the underlying numerical object.

### **Implications for the intended OEIS submission**

A link to a concise proof of Schoenfield's conjecture would still be a legitimate and useful OEIS contribution, provided the proof is presented as an application of an established identity rather than as the discovery of a new representation-theoretic result.

The most relevant sources to acknowledge inside the linked proof are:

| Purpose | Recommended source |
| --- | --- |
| Historical occurrence of the transformation | Kronecker, 1875, collected works p. 251 |
| Modern explicit bijective proof | Dujella, 2021, Example 5.1, p. 109 |
| Classical theorem | Jacobi, 1828, as proved in Hirschhorn 2000 |
| Related OEIS prior art | A025441 and A063725 |
| Independent earlier sequence appearance | Gilardi, March 1997, Example 6.4 |

Of these, ****Dujella is the most directly useful modern proof reference****, while ****Gilardi is the most important additional reference for the history of A328151 itself****.

I would distinguish between the contribution of supplying an explicit proof for Schoenfield's OEIS conjecture and a claim of discovering the mathematics underlying that proof. The first is supported by this search; the second is not.

## **7. Not covered**

The following limitations prevent this report from being certified as an exhaustive literature search under every requirement of `LITERATURE-SEARCH.md`.

| Requirement | Remaining limitation |
| --- | --- |
| OEIS live entry | A328151 was inspected through indexed text, but direct live retrieval was blocked. |
| OEIS revision history | Full chronological history was not obtained. |
| OEIS pending drafts | No reliable inspection of pending editorial material was possible. |
| OEIS sequence matching | Native whole-sequence, shifted, middle-run and difference searches were attempted but access-restricted. Web fingerprint searches were used instead. |
| OEIS cross-references | The principal mathematical cross-references were investigated, but not every entry was successfully opened. A025309, A025310 and several of A374159–A374161 were access-restricted. The entire recursive cross-reference graph was not traversed. |
| OEIS linked files | Chandler's hypotenuse table was inspected. Not all of the Manyama and Wu linked numerical files were successfully retrieved. |
| zbMATH Open | Native retrieval was restricted. Indexed web searches are not an equivalent substitute for a complete zbMATH search. |
| Google Scholar | Native search access was restricted. General mathematical full-text indexing was used instead. |
| OpenAlex and Crossref | Native API retrieval did not yield an exhaustive citation search. |
| Citation chasing | Earlier and later works were traced selectively. The required stopping condition of a complete citation round producing no additional relevant work was ****not established****. |
| Jacobi original source | The 1828 attribution was verified through a later scholarly publication, not by opening Jacobi's original text. |
| Kronecker's antecedents | Earlier works cited in the 1875 paper were not exhaustively read. The 1875 occurrence is not claimed to be the earliest possible occurrence of the transformation. |
| Earlier textbook editions | The Croatian edition of Dujella and French edition of Hellegouarch were not inspected for the exact passages. |
| Gilardi dating | The document date is verified; the first circulation or online-publication date is not. |
| Paywalled literature | Some publisher versions and bibliographic pages refused retrieval. |
| Recent talks and informal projects | Public web searches were performed, but conference proceedings, seminar recordings and unindexed talks were not exhaustively screened. |
| GitHub and Zenodo | Public indexed searches were performed. Full repository contents, private projects and unindexed datasets were not exhaustively searchable. |
| Languages | English, German, French, Italian and Russian were searched to varying depths. Chinese, Japanese, Spanish, Portuguese, Polish and other traditions were not systematically searched. |
| Search statistics | Exact total hit counts and a complete per-query machine transcript were not available. The log therefore contains NR entries, conservative inspection counts and identified search-family summaries. |

These limitations principally affect the negative finding that no independent publication of the two exact identities together was located. They do ****not**** undermine the positive findings of historical prior art or the mathematical proof.

****Final assessment for Athanor Lab:**** The intended proof is correct, and providing an explicit proof link to A328151 would be useful. However, the underlying bijection is classical, the stronger doubling property is already present in the literature and related OEIS material, and the sequence has independently documented numerical prior art from 1997. Novelty should be limited to the explicit deduction and documentation of Schoenfield's particular OEIS identities, subject to verification of the entry's pending editorial history.
