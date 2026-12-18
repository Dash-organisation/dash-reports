"""fourbar.py -- ratio of the knee four-bar over its workspace. Run geo.py first (it writes pts.npy), in this folder."""
import numpy as np, json
P=np.load("pts.npy",allow_pickle=True).item()
def R(a): c,s=np.cos(a),np.sin(a); return np.array([[c,s],[-s,c]])   # rotation about +y in (x,z)
C,B0,H,K0,A0,T0=P["C"],P["B"],P["H"],P["K"],P["A"],P["Toe"]
L=np.linalg.norm(B0-A0)
def pos(phi,th,psi):
    B=C+R(phi)@(B0-C); K=H+R(th)@(K0-H)
    A=K+R(th+psi)@(A0-K0); T=K+R(th+psi)@(T0-K0)
    return B,K,A,T
def f(phi,th,psi):
    B,K,A,T=pos(phi,th,psi); return np.linalg.norm(B-A)-L
def solve_psi(phi,th,psi0):
    psi=psi0
    for _ in range(50):
        g=f(phi,th,psi); dg=(f(phi,th,psi+1e-6)-g)/1e-6
        if abs(dg)<1e-9: return None
        step=g/dg; psi-=step
        if abs(step)<1e-12: break
    return psi if abs(f(phi,th,psi))<1e-9 else None
def ratio(phi,th,psi):
    # N = dphi/dpsi at fixed th  -> tau_knee = N * tau_cam
    e=1e-6
    dfdphi=(f(phi+e,th,psi)-f(phi-e,th,psi))/(2*e); dfdpsi=(f(phi,th,psi+e)-f(phi,th,psi-e))/(2*e)
    return -dfdpsi/dfdphi
def trans_angle(phi,th,psi):
    B,K,A,T=pos(phi,th,psi); u=A-B; v=A-K
    return np.degrees(np.arccos(abs(u@v)/np.linalg.norm(u)/np.linalg.norm(v)))
# stand pose (left): cam -0.0212, thigh 0.1296 ; knee from solve
res=[]
for th in np.linspace(-1.047,1.047,43):
    psi_prev=0.0
    for phi in np.linspace(-1.5,1.5,121):
        s=solve_psi(phi,th,psi_prev)
        if s is None: continue
        psi_prev=s
        N=ratio(phi,th,s); B,K,A,T=pos(phi,th,s)
        res.append((phi,th,s,N,trans_angle(phi,th,s),T[0]-H[0],T[1]-H[1]))
res=np.array(res)
st=solve_psi(-0.0212,0.1296,0.0)
print("stand knee psi",st,"N",ratio(-0.0212,0.1296,st),"trans angle",trans_angle(-0.0212,0.1296,st))
absN=np.abs(res[:,3])
print("samples",len(res))
for q in [5,25,50,75,95]: print("|N| pct",q,np.percentile(absN,q))
print("knee psi range deg", np.degrees(res[:,2].min()), np.degrees(res[:,2].max()))
np.save("fourbar.npy",res)
# along stance-like sweep: thigh sweep at fixed relative knee near stand
print("th  psi_deg  N  transangle")
for th in np.linspace(-0.6,0.6,7):
    phi_grid=np.linspace(-1.5,1.5,3001)
    # find phi giving knee psi == st
    best=None
    for phi in phi_grid:
        s=solve_psi(phi,th,st)
        if s is not None and abs(s-st)<2e-3: best=phi;break
    if best is not None: print(round(th,2), round(np.degrees(st),1), round(ratio(best,th,solve_psi(best,th,st)),2), round(trans_angle(best,th,solve_psi(best,th,st)),1))
