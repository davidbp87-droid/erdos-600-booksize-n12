sat_batch1.log / sat_batch2.log: CaDiCaL (python-sat) UNSAT runs.
  Note: sat_batch1.log ends mid-case (k=5,m>=49,d0=9 was stopped after
  >6 min without a verdict; that case was later closed by CP-SAT, see
  cpsat3_k5.log). All completed RESULT lines are sat=False.
cpsat3_rerun.log: CP-SAT feasible control (k=3,m>=40,d0=8, witness
  checked) and INFEASIBLE k=3,m>=41,mindeg=5,d0=7 (255.1 s).
cpsat3_k5.log: CP-SAT feasible control (k=5,m>=48,d0=9) and
  INFEASIBLE k=5,m>=49,mindeg=7,d0=9 (103.8 s).
Earlier exploratory runs (HiGHS MILP pilots, CP-SAT optimisation
attempts that timed out) are not part of the proof and are not shipped.
