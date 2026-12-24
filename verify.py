#!/usr/bin/env python3
"""Stdlib verifier for Erdős #600 finite values at n=12.

Checks, from the definitions only:
  * every shipped witness graph: edge count and all booksizes in [1,k];
  * that the shipped direct-proof logs (mindeg=0, review me24gk
    correction) contain the claimed UNSAT/INFEASIBLE verdicts;
  * negative controls (mutated witnesses must be rejected).
The SAT upper-bound runs are in sat_check.py / logs/; this file does not
trust them, it only checks witnesses and arithmetic.
"""
import itertools, json, re, sys
from fractions import Fraction

def booksizes(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n, (u, v)
        adj[u].add(v); adj[v].add(u)
    return [len(adj[u] & adj[v]) for u, v in edges], [len(a) for a in adj]

def check_witness(name, n, k, edges, expect_m):
    assert len(edges) == expect_m, (name, len(edges), expect_m)
    assert len(set(map(tuple, edges))) == len(edges), name
    b, deg = booksizes(n, [tuple(e) for e in edges])
    assert all(1 <= x <= k for x in b), (name, sorted(b))
    print(f"OK {name}: n={n} k={k} m={len(edges)} degrees={sorted(deg)} "
          f"booksize min={min(b)} max={max(b)}")
    return b

def circulant(n, diffs):
    E = set()
    for i in range(n):
        for d in diffs:
            E.add(tuple(sorted((i, (i + d) % n))))
    return sorted(E)

def complete_multipartite(parts):
    verts, s = [], 0
    for p in parts:
        verts.append(list(range(s, s + p))); s += p
    return sorted((u, v) for i in range(len(parts))
                  for j in range(i + 1, len(parts))
                  for u in verts[i] for v in verts[j])

def complete_minus_matching(n):
    return [(u, v) for u, v in itertools.combinations(range(n), 2)
            if not (u % 2 == 0 and v == u + 1)]

# Annealing witnesses (found by anneal.cpp, checked here from definition)
K3_40 = [(0,1),(0,3),(0,4),(0,6),(0,7),(0,8),(1,2),(1,3),(1,4),(1,6),
         (1,9),(1,10),(2,4),(2,5),(2,6),(2,8),(2,10),(3,5),(3,7),(3,8),
         (3,9),(4,5),(4,7),(4,8),(4,11),(5,6),(5,9),(5,10),(5,11),(6,7),
         (6,8),(6,9),(6,11),(7,9),(7,10),(7,11),(8,10),(8,11),(9,10),(10,11)]
K5_48 = [(0,2),(0,4),(0,5),(0,6),(0,7),(0,9),(0,10),(0,11),(1,3),(1,4),
         (1,5),(1,6),(1,8),(1,9),(1,10),(1,11),(2,3),(2,4),(2,5),(2,6),
         (2,8),(2,10),(2,11),(3,4),(3,5),(3,7),(3,8),(3,10),(3,11),(4,5),
         (4,6),(4,7),(4,9),(5,8),(5,9),(5,10),(6,7),(6,8),(6,9),(6,10),
         (7,8),(7,9),(7,10),(7,11),(8,9),(8,11),(9,11),(10,11)]
K7_55 = [(0,1),(0,4),(0,5),(0,6),(0,7),(0,8),(0,9),(0,10),(0,11),(1,2),
         (1,3),(1,5),(1,6),(1,7),(1,8),(1,10),(1,11),(2,4),(2,5),(2,6),
         (2,7),(2,8),(2,9),(2,10),(2,11),(3,4),(3,5),(3,6),(3,7),(3,8),
         (3,9),(3,10),(3,11),(4,6),(4,7),(4,8),(4,9),(4,10),(4,11),(5,6),
         (5,7),(5,8),(5,9),(5,11),(6,7),(6,9),(6,11),(7,8),(7,9),(7,10),
         (8,10),(8,11),(9,10),(9,11),(10,11)]

def main():
    # Exact-cell witnesses
    check_witness("M2(12)>=36 circulant(1,2,5)", 12, 2, circulant(12, (1,2,5)), 36)
    check_witness("M4(12)>=48 K4,4,4", 12, 4, complete_multipartite((4,4,4)), 48)
    check_witness("M6(12)>=54 K3,3,3,3", 12, 6, complete_multipartite((3,3,3,3)), 54)
    check_witness("M8(12)>=60 K12-matching", 12, 8, complete_minus_matching(12), 60)
    check_witness("M9(12)>=60 K12-matching", 12, 9, complete_minus_matching(12), 60)
    check_witness("M10(12)>=66 K12", 12, 10,
                  list(itertools.combinations(range(12), 2)), 66)
    # Lower-bound witnesses for the three cells not closed here
    check_witness("M3(12)>=40 anneal", 12, 3, K3_40, 40)
    check_witness("M5(12)>=48 anneal", 12, 5, K5_48, 48)
    check_witness("M7(12)>=55 anneal", 12, 7, K7_55, 55)

    # CORRECTION 2026-12-24 (review me24gk): the vertex-deletion
    # recurrence formerly checked here is INVALID (deleting a vertex
    # can leave an edge in no triangle) and is withdrawn. Upper bounds
    # for k=2..7 now come from direct SAT/CP-SAT runs with mindeg=0;
    # check the shipped logs contain every claimed verdict.
    import glob
    logtext = ""
    for f in sorted(glob.glob("logs/direct_*.log")):
        logtext += open(f).read()
    need = []
    for k, atleast, d0s in [(2,37,range(7,12)), (3,41,range(7,12)),
                            (4,49,range(9,12)), (5,49,range(9,12)),
                            (6,55,range(10,12)), (7,56,range(10,12))]:
        for d0 in d0s:
            need.append((k, atleast, d0))
    for k, atleast, d0 in need:
        pat = (rf"n=12 k={k} atleast={atleast} mindeg=0 d0={d0} "
               rf"(status=INFEASIBLE|.*\nRESULT sat=False)")
        assert re.search(pat, logtext), (k, atleast, d0)
    print(f"OK direct proof logs: {len(need)} UNSAT/INFEASIBLE verdicts, mindeg=0")

    # Complement argument for k=8,9 (independent of the n=11 row):
    # book_G(uv) <= 9 forces the complement H to have no two isolated
    # vertices joined in G... in fact e(H)>=6: 5 edges cover <=10 of 12
    # vertices, leaving two H-isolated u,v with book_G(uv)=10.
    assert 2 * 5 < 12 and 66 - 6 == 60
    print("OK complement bound M8(12),M9(12) <= 60 (e(complement)>=6)")

    # Negative controls: mutations must be rejected.
    def rejected(name, n, k, edges):
        try:
            b, _ = booksizes(n, [tuple(e) for e in edges])
            ok = all(1 <= x <= k for x in b)
        except AssertionError:
            ok = False
        assert not ok, f"negative control NOT rejected: {name}"
        print(f"OK negative control rejected: {name}")

    base = circulant(12, (1,2,5))
    rejected("circulant + extra edge (0,3)", 12, 2, base + [(0,3)])
    rejected("circulant with vertex 0 isolated except (0,1)", 12, 2,
             [e for e in base if 0 not in e] + [(0,1)])
    rejected("K4,4,4 checked at k=3", 12, 3, complete_multipartite((4,4,4)))
    rejected("K12-matching checked at k=7", 12, 7, complete_minus_matching(12))
    rejected("K3 witness checked at k=2", 12, 2, K3_40)
    rejected("empty graph booksize claim", 12, 2, [(0,1)])

    print("ALL CHECKS PASS")

if __name__ == "__main__":
    main()
