import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def solve(n,k,atleast,mindeg=0,d0=None,tlim=None):
    pool=IDPool(); clauses=[]
    edges=list(itertools.combinations(range(n),2))
    x={e:pool.id(('x',)+e) for e in edges}
    tris=list(itertools.combinations(range(n),3)); y={}
    for t in tris:
        yt=pool.id(('y',)+t); y[t]=yt
        es=[x[e] for e in itertools.combinations(t,2)]
        for e in es: clauses.append([-yt,e])
        clauses.append([yt]+[-e for e in es])
    for (u,v) in edges:
        ts=[y[t] for t in tris if u in t and v in t]
        # book>=1 if edge: -x OR OR ts
        clauses.append([-x[(u,v)]]+ts)
        # book<=k if edge, and book=0 if no edge (y implies edges already): atmost k among ts OR not x -> encode atmost k with literal -x as extra? sum ts <= k + (something) ; use atmost k+? Instead: for each (k+1)-subset of ts, clause [-x]+[-t for t in subset]
        for sub in itertools.combinations(ts,k+1):
            clauses.append([-x[(u,v)]]+[-t for t in sub])
    # cardinality m>=atleast
    enc=CardEnc.atleast(lits=list(x.values()),bound=atleast,vpool=pool,encoding=EncType.seqcounter)
    clauses+=enc.clauses
    if mindeg:
        for v in range(n):
            lits=[x[(min(v,u),max(v,u))] for u in range(n) if u!=v]
            clauses+=CardEnc.atleast(lits=lits,bound=mindeg,vpool=pool,encoding=EncType.seqcounter).clauses
    if d0 is not None:
        for j in range(1,n): clauses.append([x[(0,j)]] if j<=d0 else [-x[(0,j)]])
        for v in range(n):
            lits=[x[(min(v,u),max(v,u))] for u in range(n) if u!=v]
            clauses+=CardEnc.atmost(lits=lits,bound=d0,vpool=pool,encoding=EncType.seqcounter).clauses
    print(f"n={n} k={k} atleast={atleast} mindeg={mindeg} d0={d0} vars={pool.top} clauses={len(clauses)}",flush=True)
    t0=time.time()
    with Cadical153(bootstrap_with=clauses) as s:
        sat=s.solve()
        print(f"RESULT sat={sat} time={time.time()-t0:.1f}",flush=True)
        if sat:
            model=set(s.get_model()); sel=[e for e in edges if x[e] in model]
            adj={i:set() for i in range(n)}
            for u,v in sel: adj[u].add(v);adj[v].add(u)
            print("EDGES",len(sel),sel); print("BOOKS",sorted(len(adj[u]&adj[v]) for u,v in sel))
for spec in sys.argv[1:]:
    p=spec.split(':'); solve(int(p[0]),int(p[1]),int(p[2]),int(p[3]),None if p[4]=='-' else int(p[4]))
