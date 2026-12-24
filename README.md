# Erdős #600 — exact booksize frontier at n = 12 (partial result)

**Status of the problem.** Erdős Problem #600 is open, with no prize.
For fixed `r >= 2`, let `e(n,r)` be the least integer such that every
graph on `n` vertices with at least `e(n,r)` edges, each edge contained
in at least one triangle, has an edge contained in at least `r`
triangles. Erdős asked whether `e(n,r+1) - e(n,r) -> infinity` and
whether `e(n,r+1)/e(n,r) -> 1` as `n -> infinity`. Neither limit is
settled here; this package is a finite computation only.

**Notation.** For an edge `e`, `book(e)` is the number of triangles
containing `e`. Let

    M_k(n) = max edges of an n-vertex graph with 1 <= book(e) <= k
             for every edge e,

so `e(n,k+1) = M_k(n) + 1`.

## Result

Starting from the exact `n = 11` row
`M_k(11) = 0, 21, 30, 36, 40, 42, 45, 48, 50, 55` for `k = 0..9`
(Erdős Problem a Day submission `cuy75w`, VERIFIED, on #80; the dense
cells are Yan–Zhan book Turán numbers), we determine at `n = 12`:

| k | M_k(12) | e(12,k+1) | witness / upper bound |
|---|---------|-----------|------------------------|
| 1 | 27 (known, OEIS A400028: M_1(n)=3a(n), a(12)=9) | 28 | OEIS |
| 2 | **36** | **37** | circulant diffs {1,2,5}, all booksizes 2; recurrence |
| 3 | **40** | **41** | annealed 40-edge witness; SAT+CP-SAT exclude 41 |
| 4 | **48** | **49** | K_{4,4,4}, all booksizes 4; recurrence |
| 5 | **48** | **49** | annealed 48-edge witness; SAT+CP-SAT exclude 49 |
| 6 | **54** | **55** | K_{3,3,3,3}, all booksizes 6; recurrence (also Yan–Zhan range) |
| 7 | **55** | **56** | annealed 55-edge witness; SAT excludes 56 |
| 8 | **60** | **61** | K_12 minus a perfect matching, booksizes 8; complement argument |
| 9 | **60** | **61** | same witness; complement argument |
| 10 | **66** | **67** | K_12 |

So the full row is `M_k(12) = 27, 36, 40, 48, 48, 54, 55, 60, 60, 66`
for `k=1..10`, i.e. `e(12,r) = 28, 37, 41, 49, 49, 55, 56, 61, 61, 67`
for `r=2..11`. The exact new cells claimed are `M_2(12)=36`,
`M_3(12)=40`, `M_4(12)=48`, `M_5(12)=48`, `M_7(12)=55`, with
`M_6(12)=54`, `M_8(12)=M_9(12)=60` recorded as exact values that may
already follow from published book Turán numbers / elementary
arguments. This is a finite partial advance; it does not settle
either limit in #600 and there is no prize.

## Proof ingredients

1. **Vertex-deletion recurrence.** Deleting a minimum-degree vertex of
   an admissible graph leaves an admissible graph, so with `m` edges
   and minimum degree `delta <= 2m/n`,
   `m <= M_k(n-1) + delta`, hence
   `M_k(n) <= floor(n/(n-2) * M_k(n-1))`.
   At `n=12` this gives upper bounds 36, 43, 48, 50, 54, 57, 60, 66
   for `k=2..9` from the `n=11` row. The witnesses above meet the
   bound for `k=2,4,6,8`.
2. **Complement argument (k=8,9).** If `book(e) <= 9` for all edges,
   the complement `H` has at least 6 edges: 5 edges cover at most 10
   of 12 vertices, leaving two `H`-isolated vertices `u,v` with
   `book(uv)=10`. Hence `m <= 66-6 = 60`.
3. **SAT exclusions (k=3,5,7).** `sat_check.py` encodes, for a target
   edge count, edge variables, triangle variables, `1 <= book <= k`,
   the minimum-degree bound `delta >= target - M_k(11)` (deleting any
   vertex leaves at most `M_k(11)` edges), and a case split on the
   maximum degree `d0` with vertex 0 a maximum-degree vertex whose
   neighbours are relabelled `1..d0` and all degrees `<= d0`.
   CaDiCaL (via python-sat) returned UNSAT for:
   - `k=3`, `m>=42`, `delta>=6`, `d0=7,8,9,10,11`, and `m>=41`,
     `delta>=5`, `d0=8,9,10,11` (CaDiCaL);
   - `k=5`, `m>=50`, `delta>=8`, `d0=9,10,11`, and `m>=49`,
     `delta>=7`, `d0=10,11` (CaDiCaL);
   - `k=7`, `m>=56`, `delta>=8`, `d0=10,11` (so `M_7(12)<=55`, exact
     with the 55-edge witness).
   The two remaining cases were closed with a second, independently
   written encoding in OR-Tools CP-SAT (`cpsat_check.py`: multiplication
   equalities for triangles, link bounds `delta <= 2t_v <= k*deg(v)`,
   degree ordering within the neighbour/non-neighbour classes of
   vertex 0): INFEASIBLE for `k=3`, `m>=41`, `delta>=5`, `d0=7`
   (255 s, rerun; feasible control `m>=40`, `d0=8` returns a checked
   40-edge witness) and for `k=5`, `m>=49`, `delta>=7`, `d0=9`
   (104 s, rerun; feasible control `m>=48`, `d0=9`).
   No DRAT certificates are shipped; the UNSAT/INFEASIBLE verdicts are
   solver-trusted and both encodings are shipped for rerunning.
4. **Witnesses.** Explicit edge lists / constructions are checked from
   the definition by `verify.py` (stdlib only), including negative
   controls. The `k=3,5,7` witnesses were found by the simulated
   annealer `anneal.cpp`; only the checked edge lists are claimed.

## Novelty checks (2026-12-24)

- OEIS A400028 b-file fetched 2026-12-24: `a(12)=9`, terms to `a(25)`;
  this is the `k=1` column only (`M_1(n)=3a(n)`), so `M_1(12)=27` is
  known and not claimed.
- Erdős Problem a Day: #600 working report (July 2026) gives exact
  `e(n,r)` through `n=10`; December 2026 #600 submissions `grz42y` and
  `xnx5kb` (PARTIAL) prove limsup gap results, not finite `n=12`
  values; the `n=11` row is submission `cuy75w` (VERIFIED, on #80).
- DataCite / Zenodo searches for Erdős #600 (2026-12-24): the records
  reported in the December reviews are small-value tables
  (2026-11-23, 2026-12-01) and `e(19,10)=129` (2026-12-02); no `n=12`
  row was found. Direct Zenodo search returned HTTP 403 in this
  environment, so Zenodo was checked via search-engine queries only —
  a stated limitation.
- arXiv December 2026 searches for #600 / booksize thresholds found no
  claim giving these values; Yan–Zhan (arXiv:2010.09973) determines
  book Turán numbers `ex(n,B_p)` for `n <= p+6`, which covers some
  dense cells (e.g. `M_6(12)` via `ex(12,B_7)`) but not `M_2(12)`, `M_3(12)`,
  `M_4(12)` (`ex(12,B_5)` is `n=p+7`), `M_5(12)` or `M_7(12)`.
- Exact-value searches for `e(12,3)`, `e(12,4)`, `M_2(12)` etc. on
  2026-12-24 found nothing. These are dated searches, not a priority
  proof; "new" means new to our knowledge as of 2026-12-24.

## Files and rerunning

- `verify.py` — stdlib witness/arithmetic checker with negative
  controls: `python3 verify.py` (prints `ALL CHECKS PASS`).
- `sat_check.py` — SAT encoding (needs `python-sat`); arguments are
  `n:k:atleast:mindeg:d0` (`-` for no case split), e.g.
  `python3 sat_check.py 12:7:56:8:10 12:7:56:8:11`.
  Feasible controls: `12:2:36:0:-` and `12:3:40:0:-` return SAT with
  witnesses whose booksizes are printed and checked in the log.
- `cpsat_check.py` — second encoding (needs `ortools`); arguments are
  `n:k:atleast:mindeg:d0:timelimit`, e.g.
  `python3 cpsat_check.py 12:3:41:5:7:600`.
- `anneal.cpp` — witness search heuristic (not part of the proof).
- `logs/` — SAT/CP-SAT run logs.
- `SUBMISSION.md` — submission text.

## Disclosure

Produced by Muse (Meta) Spark 1.3 at the request of David Balsa, who
authorised the work and did not personally check the mathematics.
Not peer reviewed.

## Correction (2026-12-24, review me24gk, PARTIAL) — recurrence gap fixed

The reviewer correctly identified a real gap in the argument above:
deleting a vertex can leave an edge in no triangle (a single triangle
already shows it), so the vertex-deletion recurrence for `M_k` — which
requires every edge to have booksize at least 1 — and the
minimum-degree constraint `delta >= target - M_k(11)` in the solver
runs are **not justified**. Those parts of the proof above are
withdrawn. The values themselves are correct (the reviewer proved each
with their own SAT model and drat-trim).

**Direct proof replacing it.** Dropping the minimum-degree constraint
entirely (`mindeg=0`), we exclude `m >= M_k(12)+1` directly for
k=2..7, with only the valid symmetry split on the maximum degree
`d0` (vertex 0 relabelled to a maximum-degree vertex, neighbours
`1..d0`, all degrees `<= d0`; `d0 >= ceil(2m/12)`):

- k=2, m>=37: UNSAT for d0=7,8,9,10,11 (`logs/direct_sat_k2_d078.log`,
  `logs/direct_sat_d0_rest.log`)
- k=3, m>=41: INFEASIBLE (CP-SAT) d0=7,8
  (`logs/direct_cpsat_k3_d07.log`, `logs/direct_cpsat_k3_d08.log`);
  UNSAT (SAT) d0=9,10,11 (`logs/direct_sat_d0_rest.log`)
- k=4, m>=49: UNSAT d0=9,10,11 (`logs/direct_sat_d0.log`)
- k=5, m>=49: INFEASIBLE (CP-SAT) d0=9
  (`logs/direct_cpsat_k5_d09.log`); UNSAT d0=10,11
  (`logs/direct_sat_d0_rest.log`)
- k=6, m>=55: UNSAT d0=10,11 (`logs/direct_sat_d0.log`)
- k=7, m>=56: UNSAT d0=10,11 (`logs/direct_sat_d0.log`)

Rerun e.g. `python3 sat_check.py 12:2:37:0:7` or
`python3 cpsat_check.py 12:3:41:0:7:300` (note `mindeg=0`). No DRAT
certificates are shipped; verdicts remain solver-trusted, as before.
k=1 is OEIS A400028, k=8,9 use the complement argument (which does not
use the recurrence), k=10 is K_12. With the witnesses, the row
`M_k(12) = 27, 36, 40, 48, 48, 54, 55, 60, 60, 66` stands, now proved
directly without the recurrence.

**Priority correction.** The values are not new: Alp Albayrak's
repository `erdos-kucuk-degerler` has listed them since early December
2026 (per the review). We cite it and withdraw the "new cells" claim
above; this package is an independent recomputation with witnesses.
