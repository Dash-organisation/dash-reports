"""legkin.py -- planar (sagittal) kinematics/statics of the DASH-01 LEFT leg, driven by MuJoCo FK.
Units SI (m, rad, N, N.m). Frame: world x = forward, z = up (MuJoCo export frame, torso fixed at origin).
Actuated joints: cam (Revolute-38) and thigh (Revolute-33). Passive: pushrod(-37), knee(-34), ankle(-35),
achilles rod(-36). Loops closed by solving the 'connect' site pairs in the x-z plane (y mismatch ignored).
Architectures:
  'current' : EXPORT_assembly-v36_closed.xml as exported (rod on thigh 65 mm below knee -> heel, TENSION)
  'new'     : variant made by make_variant(): rod from A (thigh, above knee) -> B (foot, 0.13 m ahead of ankle)
"""
import numpy as np, mujoco, xml.etree.ElementTree as ET
from scipy.optimize import least_squares

BODY = dict(thigh='EXPORT_thigh_left-v3_1', tibia='EXPORT_tibia_left-v2_1', foot='EXPORT_foot-v4_1',
            ach='EXPORT_achilles_left-v7_1', cam='EXPORT_cam_left-v3_1', push='EXPORT_pushrod_left-v3_1')
JNT = dict(thigh='Revolute-33', knee='Revolute-34', ankle='Revolute-35', ach='Revolute-36',
           cam='Revolute-38', push='Revolute-37')
KNEE_LINK, KNEE_TGT = 'loop_knee_L_link', 'loop_knee_L_target'
ACH_LINK, ACH_TGT = 'loop_achilles_L_link', 'loop_achilles_L_target'
# joint ranges of the CAD export (left leg), rad. cam and achilles are unlimited in the export.
LIMITS = dict(thigh=(-0.3984, 1.172396), knee=(-0.186058, 1.053125), ankle=(-1.553462, 0.453667),
              push=(-1.321664, 3.216192))

def cross2(a, b): return a[0]*b[1]-a[1]*b[0]

class Leg:
    def __init__(self, xml):
        self.m = mujoco.MjModel.from_xml_path(xml); self.d = mujoco.MjData(self.m)
        g = lambda t, n: mujoco.mj_name2id(self.m, t, n)
        O = mujoco.mjtObj
        self.adr = {k: self.m.jnt_qposadr[g(O.mjOBJ_JOINT, v)] for k, v in JNT.items()}
        self.bid = {k: g(O.mjOBJ_BODY, v) for k, v in BODY.items()}
        self.s_kl, self.s_kt = g(O.mjOBJ_SITE, KNEE_LINK), g(O.mjOBJ_SITE, KNEE_TGT)
        self.s_al, self.s_at = g(O.mjOBJ_SITE, ACH_LINK), g(O.mjOBJ_SITE, ACH_TGT)
        self.u = np.zeros(4)                       # passive guess [push, knee, ankle, ach]
        self.q0 = np.zeros(self.m.nq)
        self._toe_local = None
    def set(self, qc, qt, u):
        q = self.q0.copy(); a = self.adr
        q[a['cam']] = qc; q[a['thigh']] = qt
        q[a['push']], q[a['knee']], q[a['ankle']], q[a['ach']] = u
        self.d.qpos[:] = q; mujoco.mj_kinematics(self.m, self.d)
    def res(self, u, qc, qt):
        self.set(qc, qt, u); d = self.d
        r1 = d.site_xpos[self.s_kl]-d.site_xpos[self.s_kt]; r2 = d.site_xpos[self.s_al]-d.site_xpos[self.s_at]
        return np.array([r1[0], r1[2], r2[0], r2[2]])
    def _newton(self, u, qc, qt, iters=40, h=1e-7):
        for _ in range(iters):
            r = self.res(u, qc, qt)
            if np.max(np.abs(r)) < 1e-13: return u, True
            Jm = np.zeros((4, 4))
            for i in range(4):
                e = np.zeros(4); e[i] = h
                Jm[:, i] = (self.res(u+e, qc, qt)-self.res(u-e, qc, qt))/(2*h)
            try: du = np.linalg.solve(Jm, -r)
            except np.linalg.LinAlgError: return u, False
            n = np.max(np.abs(du))
            if n > 0.3: du *= 0.3/n
            u = u+du
        return u, np.max(np.abs(self.res(u, qc, qt))) < 1e-10
    def solve(self, qc, qt, u0=None, tol=1e-8):
        u0 = self.u if u0 is None else np.asarray(u0, float)
        u, ok = self._newton(u0.copy(), qc, qt)
        if not ok:
            s = least_squares(self.res, u0, args=(qc, qt), method='lm', xtol=1e-14, ftol=1e-14, gtol=1e-14)
            u, ok = self._newton(s.x, qc, qt)
        ok = ok and np.max(np.abs(self.res(u, qc, qt))) < tol
        if ok: self.u = u.copy()
        self.set(qc, qt, u)
        return u, ok
    # ---- geometry helpers (call after set/solve) ----
    def xz(self, p): return np.array([p[0], p[2]])
    def pose(self):
        d = self.d; f = self.bid['foot']; R = d.xmat[f].reshape(3, 3)
        Q = self.xz(d.xpos[f])
        A = self.xz(d.xpos[self.bid['ach']]); B = self.xz(d.site_xpos[self.s_at])
        knee = self.xz(d.xpos[self.bid['tibia']])
        return dict(Q=Q, A=A, B=B, knee=knee, Rf=R, foot_pitch=np.arctan2(-R[2, 0], R[0, 0]))
    def set_toe_local(self, p_world_xz_at_q0):
        self.solve(0, 0, np.zeros(4)); f = self.bid['foot']; R = self.d.xmat[f].reshape(3, 3)
        pw = np.array([p_world_xz_at_q0[0], 0, p_world_xz_at_q0[1]])
        self._toe_local = R.T @ (pw-np.array([self.d.xpos[f][0],0,self.d.xpos[f][2]]))
    def toe(self):
        f = self.bid['foot']; R = self.d.xmat[f].reshape(3, 3)
        return self.xz(R @ self._toe_local + self.d.xpos[f])
    def heel(self, local):
        f = self.bid['foot']; R = self.d.xmat[f].reshape(3, 3); return self.xz(R @ local + self.d.xpos[f])
    # ---- statics ----
    def rod_force(self, F, P):
        """F=(Fx,Fz) ground force ON the foot applied at world point P (xz). Foot treated massless.
        returns N (>0 = rod in COMPRESSION, <0 = TENSION), ankle pin reaction on foot (xz)."""
        p = self.pose(); Q, A, B = p['Q'], p['A'], p['B']
        u = (B-A)/np.linalg.norm(B-A)
        N = -cross2(P-Q, F)/cross2(B-Q, u)
        Rq = -(np.asarray(F)+N*u)
        return N, Rq, u
    def motor_torque(self, qc, qt, F, P_fun, h=1e-6):
        """virtual work: tau = -J^T F, J = dP/d(qc,qt) (finite diff, loops re-solved)."""
        u0 = self.u.copy(); J = np.zeros((2, 2))
        for i, (dc, dt) in enumerate([(h, 0), (0, h)]):
            up, ok1 = self.solve(qc+dc, qt+dt, u0); Pp = P_fun()
            um, ok2 = self.solve(qc-dc, qt-dt, u0); Pm = P_fun()
            J[:, i] = (Pp-Pm)/(2*h)
        self.solve(qc, qt, u0)
        return -J.T @ np.asarray(F), J

def make_variant(src, dst, A_xz, B_foot_xz, y_rod=-0.0055, y_site=-0.002, y_B=-0.02249):
    """Write XML where the LEFT achilles rod runs from A (thigh frame, x,z) to B (foot frame, x,z)."""
    leg = Leg(src); leg.solve(0, 0, np.zeros(4)); d = leg.d
    th, ft = leg.bid['thigh'], leg.bid['foot']
    Rth = d.xmat[th].reshape(3, 3); Rf = d.xmat[ft].reshape(3, 3)
    Aw = d.xpos[th] + Rth @ np.array([A_xz[0], 0, A_xz[1]])
    Bw = d.xpos[ft] + Rf @ np.array([B_foot_xz[0], 0, B_foot_xz[1]])
    dx, dz = Bw[0]-Aw[0], Bw[2]-Aw[2]; L = float(np.hypot(dx, dz)); ang = float(np.arctan2(dz, -dx))
    tree = ET.parse(src); root = tree.getroot()
    for b in root.iter('body'):
        if b.get('name') == BODY['ach']:
            b.set('pos', f"{float(A_xz[0])!r} {y_rod!r} {float(A_xz[1])!r}"); b.set('euler', f"0 {ang!r} 0")
            for j in b.iter('joint'): j.set('pos', '0 0 0')
            for s in b.iter('site'): s.set('pos', f"{-L!r} {float(y_site)!r} 0")
    for s in root.iter('site'):
        if s.get('name') == ACH_TGT: s.set('pos', f"{float(B_foot_xz[0])!r} {float(y_B)!r} {float(B_foot_xz[1])!r}")
    tree.write(dst)
    return L
