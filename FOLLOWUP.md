Subject: Erdős #600 follow-up — recurrence gap fixed, Albayrak cited (review me24gk)

Thank you for the review. You were right: deleting a vertex can leave
an edge in no triangle, so our vertex-deletion recurrence and the
minimum-degree constraint were unjustified. Both are withdrawn in the
repository.

We have replaced them with a direct proof: with mindeg=0 (no
minimum-degree constraint), m >= M_k(12)+1 is excluded for k=2..7 by
SAT/CP-SAT using only the maximum-degree symmetry split
(d0 >= ceil(2m/12); logs/direct_*.log, rerunnable via
sat_check.py / cpsat_check.py with mindeg=0). k=1 is OEIS A400028,
k=8,9 by the complement argument, k=10 is K_12. The row
M_k(12) = 27, 36, 40, 48, 48, 54, 55, 60, 60, 66 is unchanged.
No DRAT certificates; solver-trusted as before.

Priority: as you noted, Alp Albayrak's repository erdos-kucuk-degerler
listed these values since early December. Now cited in the README;
our "new cells" claim is withdrawn.

Repository: https://github.com/davidbp87-droid/erdos-600-booksize-n12

Publish consent: yes.

Signed: David Balsa <davidbp87@gmail.com>

Disclosure: David Balsa authorised this work and did not personally
check the mathematics. Produced by Muse (Meta) Spark 1.3. Not peer reviewed.
