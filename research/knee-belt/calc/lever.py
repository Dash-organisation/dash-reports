"""lever.py -- knee torque from a vertical ground force. Run geo.py first (it writes pts.npy), in this folder."""
import numpy as np
exec(open("fourbar.py").read().split("# stand pose")[0])
BW=15.14*9.81
st=solve_psi(-0.0212,0.1296,0.0)
print("BW N",BW)
for dpsi_deg in [-20,-10,0,10,20,30,40]:
    for th in [-0.4,0.0,0.4]:
        psi=st+np.radians(dpsi_deg)
        B,K,A,T=pos(0,th,psi)
        # toe must be under hip-ish in stance; lever arm of vertical GRF about knee
        lev=abs(T[0]-K[0]); levh=abs(T[0]-H[0])
        print(f"dknee {dpsi_deg:+3d} th {th:+.1f}  knee lever {lev*1000:5.0f} mm  hip lever {levh*1000:5.0f} mm  knee tau @1BW {lev*BW:5.1f}  @3BW {3*lev*BW:5.1f}")
