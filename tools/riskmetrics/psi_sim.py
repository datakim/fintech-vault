import numpy as np
rng = np.random.default_rng(7)
B0, B1, B2 = -3.2, 0.9, 0.6   # true logit: x1 = 부채 부담(높을수록 위험), x2 = 최근 조회·연체 신호
def gen(n, m1=0.0, m2=0.0, shift=0.0, x2_obs_bias=0.0):
    x1 = rng.normal(m1, 1, n); x2 = rng.normal(m2, 1, n)
    p = 1/(1+np.exp(-(B0+shift+B1*x1+B2*x2)))
    y = rng.random(n) < p
    x2o = x2 + x2_obs_bias           # 관측값이 실제와 다르게 찍히는 경우
    score = 1/(1+np.exp(-(B0+B1*x1+B2*x2o)))  # 모델은 dev에서 맞게 적합됐다고 가정
    return x1, x2o, score, y, p
def edges_from(v, k=10):
    q = np.quantile(v, np.linspace(0,1,k+1)); q[0]=-np.inf; q[-1]=np.inf; return q
def dist(v, e): return np.histogram(v, e)[0]/len(v)
def psi(e_, a_, eps=1e-4):
    e_=np.clip(e_,eps,None); a_=np.clip(a_,eps,None); return float(np.sum((a_-e_)*np.log(a_/e_)))
M=100_000
dx1,dx2,ds,dy,_=gen(M)
E=edges_from(ds); E1=edges_from(dx1); E2=edges_from(dx2)
print("dev bad rate %.6f"%dy.mean())
def report(name, **kw):
    x1,x2,s,y,p=gen(20_000,**kw)
    P=psi(dist(ds,E),dist(s,E)); C1=psi(dist(dx1,E1),dist(x1,E1)); C2=psi(dist(dx2,E2),dist(x2,E2))
    print(f"\n== {name}: PSI {P:.3f} CSI x1 {C1:.3f} x2 {C2:.3f} | pred {s.mean():.6f} actual {y.mean():.6f} ratio {y.mean()/s.mean():.4f} PSIraw {P:.5f}")
    idx=np.digitize(s,E[1:-1])
    for b in range(10):
        m=idx==b
        print(f" bin{b+1}: share {m.mean():.3f} (dev .100) pred {s[m].mean():.4f} act {y[m].mean():.4f}")
report("base", )
report("A channel (low-risk inflow)", m1=-0.6, m2=-0.2)
report("B downturn", shift=0.45)
report("C compensating: x1 riskier, x2 recorded lower", m1=0.35, x2_obs_bias=-0.525)
# null distribution of PSI by segment size
print()
for N in [300, 1000, 3000, 20000]:
    vals=[]
    for _ in range(2000):
        _,_,s,_,_=gen(N); vals.append(psi(dist(ds,E),dist(s,E)))
    vals=np.array(vals)
    print(f"N={N}: mean {vals.mean():.4f} p95 {np.quantile(vals,.95):.4f} P(>0.1) {np.mean(vals>0.1):.3f}  approx mean {(9)*(1/N+1/M):.4f} p95 {16.92*(1/N+1/M):.4f}")
print()
for N,k in [(200,10),(300,20),(150,10)]:
    Ek=edges_from(ds,k); vals=[]
    for _ in range(4000):
        _,_,s,_,_=gen(N); vals.append(psi(dist(ds,Ek),dist(s,Ek)))
    vals=np.array(vals); print(f"N={N} bins={k}: mean {vals.mean():.4f} p95 {np.quantile(vals,.95):.4f} P(>0.1) {np.mean(vals>0.1):.3f}")
