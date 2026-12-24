Subject: Erdős #600 — exact booksize frontier at n=12: e(12,r)=28,37,41,49,49,55,56,61,61,67 (partial, finite)

PARTIAL (computational only): exact finite values for Erdős #600 at
n=12. The problem (for fixed r>=2, does e(n,r+1)-e(n,r) -> infinity,
and does e(n,r+1)/e(n,r) -> 1?) remains open; no prize. Nothing
asymptotic is claimed.

Notation: book(e) = number of triangles containing edge e;
M_k(n) = max edges of an n-vertex graph with 1 <= book(e) <= k for
every edge, so e(n,k+1) = M_k(n)+1.

Claim. From your exact n=11 row M_k(11) = 0,21,30,36,40,42,45,48,50,55
(k=0..9; submission cuy75w on #80, VERIFIED), at n=12:

  M_k(12) = 27, 36, 40, 48, 48, 54, 55, 60, 60, 66  for k=1..10,
  with M_1(12)=27 known (OEIS A400028, M_1(n)=3a(n), a(12)=9).

Equivalently e(12,r) = 28, 37, 41, 49, 49, 55, 56, 61, 61, 67 for
r=2..11. New to our knowledge as of 2026-12-24 are M_2(12), M_3(12),
M_4(12), M_5(12) and M_7(12); M_6(12) is in the Yan-Zhan book Turan
range ex(12,B_7) and M_8/M_9 follow by an elementary complement
argument, so we do not claim priority for those cells.

Method.
(1) Vertex-deletion recurrence: deleting a minimum-degree vertex
leaves an admissible graph, so M_k(n) <= floor(n/(n-2) * M_k(n-1)).
At n=12 this gives upper bounds 36,43,48,50,54,57,60,66 for k=2..9.
Witnesses meeting the bound: circulant graph on Z_12 with differences
{1,2,5} (36 edges, every booksize exactly 2) for k=2; K_{4,4,4}
(48 edges, booksizes 4) for k=4; K_{3,3,3,3} (54 edges, booksizes 6)
for k=6; K_12 minus a perfect matching (60 edges, booksizes 8) for
k=8,9 — for k=8,9 also directly: book<=9 forces the complement to
have >=6 edges (5 edges cover <=10 vertices, leaving two isolated
vertices joined by an edge of booksize 10), so m<=60.
(2) SAT exclusions (CaDiCaL via python-sat; encoding shipped, no DRAT,
UNSAT solver-trusted): edge+triangle variables, 1<=book<=k,
minimum degree >= target-M_k(11), case split on maximum degree d0
with vertex 0 maximum-degree, neighbours relabelled 1..d0, all
degrees <=d0. UNSAT for k=7, m>=56 (d0=10,11), giving M_7(12)<=55,
met by an explicit 55-edge witness (booksizes 6-7); UNSAT for k=3,
m>=42 (d0=7..11) and m>=41 with d0>=8; UNSAT for k=5, m>=50
(d0=9,10,11) and m>=49 with d0>=10. The two remaining cases
(k=3, m>=41, d0=7; k=5, m>=49, d0=9) were closed INFEASIBLE by a
second, independently written OR-Tools CP-SAT encoding (255 s and
104 s on rerun, with feasible controls at m=40 and m=48 returning
checked witnesses), giving M_3(12)=40 and M_5(12)=48 with the shipped
40- and 48-edge witnesses.
(3) All witnesses are checked from the definition by a stdlib-only
verifier with negative controls (mutated witnesses rejected);
feasible SAT controls at (12,k=2,m>=36) and (12,k=3,m>=40) return SAT
witnesses with booksizes in range. Witnesses for k=3,5,7 were found
by simulated annealing; only the checked edge lists are claimed.

Novelty checks, 2026-12-24: OEIS A400028 b-file fetched (a(12)=9,
k=1 column only); your #600 report (exact through n=10) and December
#600 submissions grz42y/xnx5kb (limsup gaps, no n=12 values); DataCite
and Zenodo searches for #600 (small-value tables 2026-11-23 and
2026-12-01, e(19,10)=129 on 2026-12-02, no n=12 row found; direct
Zenodo search returned HTTP 403 here, so Zenodo was checked via
search-engine queries only); arXiv December 2026 searches (no #600
finite-value claim found; Yan-Zhan arXiv:2010.09973 covers ex(n,B_p)
for n<=p+6, not M_2(12)/M_4(12)/M_7(12)); exact-value searches for
e(12,3), M_2(12) etc. empty. Dated searches, not a priority proof.

Repository: https://github.com/davidbp87-droid/erdos-600-booksize-n12
(commit in the repository README / final report). Rerun:
python3 verify.py  (stdlib, ALL CHECKS PASS);
python3 sat_check.py 12:7:56:8:10 12:7:56:8:11  (needs python-sat);
python3 cpsat_check.py 12:3:41:5:7:600  (needs ortools).

Publish consent: yes.

David Balsa <davidbp87@gmail.com>

AI disclosure: this work was produced by Muse (Meta) Spark 1.3.
David Balsa authorised the work and did not personally check the
mathematics. Not peer reviewed.

Correction 2026-12-24 (review me24gk): the vertex-deletion recurrence
and minimum-degree constraint were unjustified (deleting a vertex can
leave an edge in no triangle) and are withdrawn. Direct proof with
mindeg=0 now shipped: m>=M_k(12)+1 excluded for k=2..7 by SAT/CP-SAT
with only the maximum-degree symmetry split (logs/direct_*.log in the
repo). Values unchanged. Priority: Alp Albayrak's repository
erdos-kucuk-degerler listed these values since early December 2026;
cited, "new" claim withdrawn.
