# Erdős problem #493 — fixed-k product-minus-sum census to 10^9 (k=3 and k=4)

**Finite partial result only, for a stronger reading of #493.** The literal
problem is already solved (see below); this package does not solve or
re-solve #493 and is not prize-eligible. It gives exact finite data for the
fixed-k representability question at k=3 and k=4.

## Problem and prior work (declared)

#493 (Schinzel's question, via Erdős) asks whether some k works such that
every sufficiently large integer is ∏a_i − Σa_i with a_i ≥ 2. Eli Seamans
observed k=2 works trivially: n = 2(n+2) − (2+(n+2)) for all n ≥ 0; the
literal statement is proved and formalized in Lean (Erdős Problem a Day
lists #493 as "Proved (Lean)", no reader submissions; Dec 2026 Lean
formalisations by OpenAgentSwarms and others). The source notes an
additional condition may have been lost from Schinzel's original question;
a natural stronger reading is whether every fixed k ≥ 3 also represents
all large integers. That is the question this census bears on, finitely:
for k=3 and k=4 we list *all* exceptions in [0, 10^9].

## Result

- k=3: exactly **8176** integers in [0,10^9] are not of the form
  abc−a−b−c (a,b,c ≥ 2); the largest is **999600741**. Exception counts by
  decade: ≤10⁶: 1793; ≤10⁷: 3392; ≤10⁸: 5590; ≤10⁹: 8176. First
  exceptions: 0,1,3,4,6,7,9,12,13,16,19,21,24,27,28,31,33,39,46,49,…
- k=4: exactly **1756** integers in [0,10^9] are not of the form
  abcd−a−b−c−d (a,b,c,d ≥ 2); the largest is **20813888**, and it is the
  *only* exception exceeding 3810540 up to 10^9 — i.e. every integer in
  (20813888, 10^9] is represented with k=4. Counts: ≤10⁶: 1723;
  ≤10⁷: 1755; ≤10⁸: 1756; ≤10⁹: 1756.

Full lists: `data/exceptions_k3_to_1e9.txt`, `data/exceptions_k4_to_1e9.txt`
(one exception per line). Whether the k=3 or k=4 exception sets are finite
is not decided here; the data are consistent with exceptions becoming
rarer (k=4 dramatically so), but no asymptotic claim is made.

## Method

Enumerate 2 ≤ a_1 ≤ … ≤ a_{k−1}; as a function of a_k ≥ a_{k−1} the value
is the arithmetic progression a_k(P−1)−S (P=∏_{i<k}a_i, S=Σ_{i<k}a_i), and
every term ≤10^9 is marked (segmented in cache-sized blocks of the value
range; segmentation does not change the marked set). Every tuple with
value ≤10^9 is enumerated once up to ordering, so unmarked ⇔ exception.
`code/census.c`; run log `logs/census_1e9.log` (k=3: 1,422,714
progressions, 2.91×10¹⁰ marks, 50 s; k=4: 10,002,620 progressions,
4.38×10¹⁰ marks, 86 s; single thread, nice -n 10).

## Verification (adversarial)

`code/verify_census.py` (log: `logs/verify_census.log`, PASS):
1. Independent numpy census (slice marking, no shared code) to 10⁶
   reproduces both exception lists up to 10⁶ exactly.
2. Every exception ≤10⁵ (822 for k=3, 1488 for k=4) confirmed
   non-representable by an exhaustive per-n equation solver
   ((n+a+b) divisible by ab−1 with quotient c≥b, etc.).
3. Witness/non-witness dichotomy verified for all n ≤ 2000.
4. Negative controls (inserted represented number, deleted exception)
   detected by the independent comparison.

## Novelty check (2026-12-26)

Searched OEIS (by description and by initial exception terms
0,1,3,4,6,7,9,12,13,16,…; no matching sequence located, hence no
b-file/Links to check; nearest hits concern sum-plus-product, different
sign), Zenodo/DataCite by problem number/title, Erdős Problem a Day
problem page (no submissions; literal problem proved via k=2) and
December 2026 claims generally (Lean formalisations of the k=2 identity).
No fixed-k=3/4 representability census was located in these searches;
this is a negative search result, not a priority proof. The k=2 solution
and its formalisations are declared above.

## Reproduce

```
gcc -O2 -Wall -o code/census code/census.c
nice -n 10 ./code/census 1000000000 3 data/exceptions_k3_to_1e9.txt
nice -n 10 ./code/census 1000000000 4 data/exceptions_k4_to_1e9.txt
nice -n 10 python3 code/verify_census.py   # prints PASS
```
SHA256SUMS covers all files.

## Disclosure

Work authorized by David Balsa <davidbp87@gmail.com>, who did not
personally check the mathematics. Produced with AI assistance:
Muse (Meta) Spark 1.3. Not peer reviewed. Publication consent: yes.

## Reviewer note (2026-12-27)

The Erdős Problem a Day reviewer reproduced the k=3 list in full and
the k=4 list to 10^8 (rerun to 10^9 agreeing), and suggested that
submitting the two exception sequences to OEIS would be a sensible
home for them. That suggestion is the reviewer's, cited here; no OEIS
submission is claimed.
