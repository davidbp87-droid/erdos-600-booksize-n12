import itertools, sys, time
from ortools.sat.python import cp_model
def solve(n,k,atleast,mindeg,d0,tlim):
    m=cp_model.CpModel()
    edges=list(itertools.combinations(range(n),2)); ei={e:i for i,e in enumerate(edges)}
    x={e:m.NewBoolVar(f"x{e}") for e in edges}
    tris=list(itertools.combinations(range(n),3)); y={}
    for t in tris:
        yt=m.NewBoolVar(f"y{t}"); y[t]=yt
        m.AddMultiplicationEquality(yt,[x[e] for e in itertools.combinations(t,2)])
    for (u,v) in edges:
        ts=[y[t] for t in tris if u in t and v in t]
        m.Add(sum(ts)>=x[(u,v)]); m.Add(sum(ts)<=k*x[(u,v)])
    degs=[]
    for v in range(n):
        ts=[y[t] for t in tris if v in t]
        deg=sum(x[(min(v,u),max(v,u))] for u in range(n) if u!=v); degs.append(deg)
        m.Add(2*sum(ts)<=k*deg); m.Add(2*sum(ts)>=deg)
        m.Add(deg>=mindeg); m.Add(deg<=d0)
    for j in range(1,n): m.Add(x[(0,j)]==(1 if j<=d0 else 0))
    # degree ordering within neighbours / non-neighbours of 0
    for v in range(1,d0): m.Add(degs[v]>=degs[v+1])
    for v in range(d0+1,n-1): m.Add(degs[v]>=degs[v+1])
    m.Add(sum(x.values())>=atleast)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=float(tlim)
    s.parameters.num_search_workers=8
    s.parameters.log_search_progress=True
    t0=time.time(); st=s.Solve(m)
    print(f"RESULT n={n} k={k} atleast={atleast} mindeg={mindeg} d0={d0} status={s.StatusName(st)} time={time.time()-t0:.1f}",flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel=[e for e in edges if s.Value(x[e])]
        adj={i:set() for i in range(n)}
        for u,v in sel: adj[u].add(v);adj[v].add(u)
        print("EDGES",len(sel),sel); print("BOOKS",sorted(len(adj[u]&adj[v]) for u,v in sel),flush=True)
for spec in sys.argv[1:]:
    p=list(map(int,spec.split(':'))); solve(*p)
