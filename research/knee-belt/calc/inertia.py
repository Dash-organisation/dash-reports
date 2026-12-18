"""inertia.py -- inertia of shin + foot about the knee. Usage: python3 inertia.py <path to dash01.xml>, as for geo.py."""
import sys, mujoco, numpy as np
m=mujoco.MjModel.from_xml_path(sys.argv[1]); d=mujoco.MjData(m); mujoco.mj_forward(m,d)
K=d.xpos[mujoco.mj_name2id(m,1,"LegLeftNCS-v1")]
I=0; mt=0
for n in ["LegLeftNCS-v1","FootLeftNCS-v1"]:
    b=mujoco.mj_name2id(m,1,n); c=d.xipos[b]; R=d.ximat[b].reshape(3,3)
    Ic=R@np.diag(m.body_inertia[b])@R.T; r=c-K
    I+=Ic[1,1]+m.body_mass[b]*(r[0]**2+r[2]**2); mt+=m.body_mass[b]
print("shin+foot mass",mt,"I about knee (y)",I)
