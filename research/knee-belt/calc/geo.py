"""geo.py -- joint positions of the left leg, read from the robot model; writes pts.npy for fourbar.py and lever.py.
Usage: python3 geo.py <running_robot>/walk_mit/model/dash01.xml   (github.com/nathmo/running_robot, commit f4d2cae)"""
import sys, mujoco, numpy as np
M=sys.argv[1]
m=mujoco.MjModel.from_xml_path(M); d=mujoco.MjData(m)
mujoco.mj_forward(m,d)
def bp(n): return d.xpos[mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_BODY,n)].copy()
def sp(n): return d.site_xpos[mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_SITE,n)].copy()
def gp(n): return d.geom_xpos[mujoco.mj_name2id(m,mujoco.mjtObj.mjOBJ_GEOM,n)].copy()
pts=dict(C=bp("CamLeftNCS-v1"),B=bp("PushrodLeftNCS-v1"),P=sp("pushrod_tip_L"),H=bp("ThighLeftNCS-v1"),K=bp("LegLeftNCS-v1"),A=sp("leg_anchor_L"),Ank=bp("FootLeftNCS-v1"),Toe=gp("foot_L_col"))
for k,v in pts.items(): print(k, np.round(v[[0,2]],4))
x=lambda a,b: np.linalg.norm((pts[a]-pts[b])[[0,2]])
for a,b in [("C","B"),("B","P"),("P","A"),("H","K"),("K","A"),("C","H"),("K","Ank"),("Ank","Toe"),("K","Toe"),("H","Toe")]: print(a,b,round(x(a,b),4))
np.save("pts.npy",{k:v[[0,2]] for k,v in pts.items()},allow_pickle=True)
