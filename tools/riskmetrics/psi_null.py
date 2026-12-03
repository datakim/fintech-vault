import numpy as np, importlib.util, sys
exec(open('psi_sim.py').read().split('M=100_000')[0])
M=100_000
rng = np.random.default_rng(7)
dx1,dx2,ds,dy,_=gen(M)
R=4000
for N,k in [(20000,10),(3000,10),(300,10),(150,10),(300,20)]:
    Ek=edges_from(ds,k); vals=np.array([psi(dist(ds,Ek),dist(gen(N)[2],Ek)) for _ in range(R)])
    print(f"N={N} bins={k}: mean {vals.mean():.5f} approx {(k-1)*(1/N+1/M):.5f} p95 {np.quantile(vals,.95):.4f} >0.1 {np.sum(vals>0.1)}/{R} = {np.mean(vals>0.1):.4f}")
