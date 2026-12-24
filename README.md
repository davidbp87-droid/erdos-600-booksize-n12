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

At `n = 12` the exact row is:

| k | M_k(12) | e(12,k+1) | witness / upper bound |
|---|---------|-----------|------------------------|
| 1 | 27 (known, OEIS A400028: M_1(n)=3a(n), a(12)=9) | 28 | OEIS |
| 2 | **36** | **37** | circulant diffs {1,2,5}, all booksizes 2; direct SAT excludes 37 |
| 3 | **40** | **41** | annealed 40-edge witness; direct SAT+CP-SAT exclude 41 |
| 4 | **48** | **49** | K_{4,4,4}, all booksizes 4; direct SAT excludes 49 |
| 5 | **48** | **49** | annealed 48-edge witness; direct SAT+CP-SAT exclude 49 |
| 6 | **54** | **55** | K_{3,3,3,3}, all booksizes 6; direct SAT excludes 55 (also Yan–Zhan range) |
| 7 | **55** | **56** | annealed 55-edge witness; direct SAT excludes 56 |
| 8 | **60** | **61** | K_12 minus a perfect matching, booksizes 8; complement argument |
| 9 | **60** | **61** | same witness; complement argument |
| 10 | **66** | **67** | K_12 |

So the full row is `M_k(12) = 27, 36, 40, 48, 48, 54, 55, 60, 60, 66`
for `k=1..10`, i.e. `e(12,r) = 28, 37, 41, 49, 49, 55, 56, 61, 61, 67`
for `r=2..11`.

**Priority.** These values are not new: Alp Albayrak's repository
`erdos-kucuk-degerler` has listed them since early December 2026 (per
the Erdős Problem a Day review `me24gk`). This package is an
independent recomputation with explicit witnesses and a direct proof
of the upper bounds. It is a finite partial advance; it does not
settle either limit in #600 and there is no prize.

## Proof ingredients

1. **Direct SAT/CP-SAT exclusions (k=2..7).** For each `k=2..7` we
   exclude `m >= M_k(12)+1` directly, with **no minimum-degree
   assumption** (`mindeg=0`). The only symmetry split is on the
   maximum degree `d0`: vertex 0 is relabelled to a maximum-degree
   vertex, its neighbours are `1..d0`, all degrees are `<= d0`, and
   `d0 >= ceil(2m/12)`. `sat_check.py` encodes edge variables, triangle
   variables and `1 <= book <= k`; `cpsat_check.py` is a second,
   independently written OR-Tools CP-SAT encoding (multiplication
   equalities for triangles, link bounds `deg(v) <= 2t_v <= k*deg(v)`,
   degree ordering within the neighbour/non-neighbour classes of
   vertex 0). The 20 UNSAT/INFEASIBLE verdicts are:
   - k=2, m>=37: UNSAT for d0=7,8,9,10,11
     (`logs/direct_sat_k2_d078.log`, `logs/direct_sat_d0_rest.log`)
   - k=3, m>=41: INFEASIBLE (CP-SAT) d0=7,8
     (`logs/direct_cpsat_k3_d07.log`, `logs/direct_cpsat_k3_d08.log`);
     UNSAT (SAT) d0=9,10,11 (`logs/direct_sat_d0_rest.log`)
   - k=4, m>=49: UNSAT d0=9,10,11 (`logs/direct_sat_d0.log`)
   - k=5, m>=49: INFEASIBLE (CP-SAT) d0=9
     (`logs/direct_cpsat_k5_d09.log`); UNSAT d0=10,11
     (`logs/direct_sat_d0_rest.log`)
   - k=6, m>=55: UNSAT d0=10,11 (`logs/direct_sat_d0.log`)
   - k=7, m>=56: UNSAT d0=10,11 (`logs/direct_sat_d0.log`)

   No DRAT certificates are shipped; the UNSAT/INFEASIBLE verdicts are
   solver-trusted and both encodings are shipped for rerunning, e.g.
   `python3 sat_check.py 12:2:37:0:7` or
   `python3 cpsat_check.py 12:3:41:0:7:300` (note `mindeg=0`).
2. **Complement argument (k=8,9).** If `book(e) <= 9` for all edges,
   the complement `H` has at least 6 edges: 5 edges cover at most 10
   of 12 vertices, leaving two `H`-isolated vertices `u,v` with
   `book(uv)=10`. Hence `m <= 66-6 = 60`, met by K_12 minus a perfect
   matching.
3. **Known / trivial cells.** `k=1` is OEIS A400028 (`M_1(12)=27`);
   `k=10` is `K_12` (66 edges, all booksizes 10).
4. **Witnesses.** Explicit edge lists / constructions are checked from
   the definition by `verify.py` (stdlib only), including negative
   controls; `verify.py` also checks that the 20 direct-proof verdicts
   above are present in the shipped logs. The `k=3,5,7` witnesses were
   found by the simulated annealer `anneal.cpp`; only the checked edge
   lists are claimed.

## Prior values and novelty checks (2026-12-24)

- Alp Albayrak's repository `erdos-kucuk-degerler` listed this `n=12`
  row since early December 2026 (identified in review `me24gk`); no
  priority is claimed here.
- OEIS A400028 b-file fetched 2026-12-24: `a(12)=9`, terms to `a(25)`;
  this is the `k=1` column only (`M_1(n)=3a(n)`), so `M_1(12)=27` is
  known and not claimed.
- Erdős Problem a Day: #600 working report (July 2026) gives exact
  `e(n,r)` through `n=10`; December 2026 #600 submissions `grz42y` and
  `xnx5kb` (PARTIAL) prove limsup gap results, not finite `n=12`
  values.
- Yan–Zhan (arXiv:2010.09973) determines book Turán numbers
  `ex(n,B_p)` for `n <= p+6`, which covers some dense cells
  (e.g. `M_6(12)` via `ex(12,B_7)`).
- Our dated searches on 2026-12-24 (OEIS, DataCite/Zenodo via
  search-engine queries — direct Zenodo search returned HTTP 403 in
  this environment — arXiv, exact-value searches) missed Albayrak's
  repository; that limitation is recorded here rather than repeated
  as a novelty claim.

## Files and rerunning

- `verify.py` — stdlib witness/arithmetic checker with negative
  controls, also checking the direct-proof logs:
  `python3 verify.py` (prints `ALL CHECKS PASS`).
- `sat_check.py` — SAT encoding (needs `python-sat`); arguments are
  `n:k:atleast:mindeg:d0` (`-` for no case split), e.g.
  `python3 sat_check.py 12:7:56:0:10 12:7:56:0:11`.
  Feasible controls: `12:2:36:0:-` and `12:3:40:0:-` return SAT with
  witnesses whose booksizes are printed and checked in the log.
- `cpsat_check.py` — second encoding (needs `ortools`); arguments are
  `n:k:atleast:mindeg:d0:timelimit`, e.g.
  `python3 cpsat_check.py 12:3:41:0:7:300`.
- `anneal.cpp` — witness search heuristic (not part of the proof).
- `logs/` — SAT/CP-SAT run logs; the proof logs are `logs/direct_*.log`.
- `SUBMISSION.md` — original submission text, with its correction note.
- `FOLLOWUP.md` — follow-up text sent after review `me24gk`.

## Disclosure

Produced by Muse (Meta) Spark 1.3 at the request of David Balsa, who
authorised the work and did not personally check the mathematics.
Not peer reviewed.

## Correction history (2026-12-24, review me24gk)

The original version of this README argued the upper bounds for
`k=2,4,6` (and part of `k=3,5,7`) from a vertex-deletion recurrence
and a minimum-degree constraint. The reviewer correctly pointed out
that deleting a vertex can leave an edge in no triangle, so that
argument was unjustified; it has been removed from the proof above
and replaced by the direct `mindeg=0` exclusions, which the reviewer
reran (all 20 cases, no minimum-degree assumption) before raising the
verdict to VERIFIED. The values were unchanged. The original
"new cells" claim has likewise been removed: the values were already
listed by Alp Albayrak (see Priority above).
