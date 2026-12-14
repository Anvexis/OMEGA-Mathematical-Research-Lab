import numpy as np
from collections import defaultdict
rng=np.random.default_rng(236)

def rank(s,e):
    tail=np.r_[np.cumsum((s[::-1]**2))[::-1],0.]
    return int(np.flatnonzero(tail<=e*e*tail[0]+1e-14)[0])

def measures(s):
    p=s*s/np.sum(s*s); q=p[p>0]
    return np.exp(-np.sum(q*np.log(q))),1/np.sum(p*p),1/p.max()

print('OMEGA-236 | NumPy',np.__version__,'| seed 236')
rows=defaultdict(list); count=0
for n in (32,64,128):
 for t in range(10):
    A=rng.normal(size=(n,4))@rng.normal(size=(4,n)); A/=np.linalg.norm(A)
    G=rng.normal(size=(n,n)); C=rng.normal(size=(n,8))@rng.normal(size=(8,n))
    K=np.kron(rng.normal(size=(4,4)),rng.normal(size=(n//4,n//4)))
    for name,E in [('iid',G),('correlated',C),('skewed',rng.exponential(size=(n,n))-1),('mixed',G/np.linalg.norm(G)+C/np.linalg.norm(C)),('kronecker',K)]:
     E=E/np.linalg.norm(E)
     for eta in (.03,.1,.3):
      B=A+eta*E; s=np.linalg.svd(B,compute_uv=False); count+=1
      h,pr,sr=measures(s)
      for e in (.01,.05):
       r=rank(s,e); p=s*s/np.sum(s*s)
       lb=(1-e*e)**2*pr
       assert r+1e-10>=lb
       rows[n,name,eta,e].append((r,h,pr,sr,lb))
print('SVD count',count,'bound checks',count*2)
for name in ('iid','correlated','skewed','mixed','kronecker'):
 a=np.array(rows[128,name,.1,.01]); print(name,'median rank, entropy rank, participation rank, stable rank, lower bound:',np.round(np.median(a,axis=0),3))
print('sensitivity: n=128, eta=.1, tolerance=.05')
for name in ('iid','correlated','skewed','mixed','kronecker'):
 print(name,np.median(np.array(rows[128,name,.1,.05])[:,0]))
# Exact rational probability spectra with equal first and second moments.
a=np.array([.5,.5,0,0]); b=np.array([2/3,1/6,1/6,0]); assert np.isclose(a@a,b@b)
print('equal energy and second moment witness:',a,b,'moment',a@a,'ranks at 1%:',rank(np.sqrt(a),.01),rank(np.sqrt(b),.01))
# Same top eigenvalue as well, by prepending a common mass.
a=np.r_[.5,.5*a]; b=np.r_[.5,.5*b]
print('equal stable and participation ranks witness:',measures(np.sqrt(a)),measures(np.sqrt(b)),'required:',rank(np.sqrt(a),.01),rank(np.sqrt(b),.01))
assert np.isclose(a@a,b@b) and a.max()==b.max()
print('PASS')
