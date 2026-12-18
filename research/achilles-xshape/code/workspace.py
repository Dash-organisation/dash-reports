"""workspace.py -- flood-fill the (cam, thigh) joint space from the standing pose, per architecture.
Stores per reachable grid node: contact point (lowest of toe/heel sole ends), foot pitch, joint angles,
contact Jacobian, closure conditioning, rod load per unit vertical ground force.

Usage: python3 workspace.py [step in rad] [path to EXPORT_assembly-v36_closed.xml]
The model is in dash-cad (models/v2-standing-f36/). By default it is read from a clone next to dash-reports.
model_new.xml (rod from the thigh to the front of the foot) is written next to it for the run, then removed."""
import os, sys, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legkin import *
from collections import deque

SOLE_Z = -0.863; TOE_X0, HEEL_X0 = 0.16431573, -0.1168      # sole end points at the standing pose (q=0), world
Z_HIP = -0.0561                                            # hip-pitch axis height in torso frame (hip height h = Z_HIP - z_contact)
MU = 0.5                                                    # friction cone used for rod-load bounds

def make_leg(xml):
    leg = Leg(xml); leg.solve(0, 0, np.zeros(4)); f = leg.bid['foot']; R = leg.d.xmat[f].reshape(3, 3)
    p0 = np.array([leg.d.xpos[f][0], 0, leg.d.xpos[f][2]])
    leg.toe_loc = R.T @ (np.array([TOE_X0, 0, SOLE_Z])-p0); leg.heel_loc = R.T @ (np.array([HEEL_X0, 0, SOLE_Z])-p0)
    leg.pitch0 = leg.pose()['foot_pitch']
    return leg

def contact(leg):
    T = leg.heel(leg.toe_loc); H = leg.heel(leg.heel_loc)
    return (T, 'toe') if T[1] <= H[1] else (H, 'heel')

def node(leg, qc, qt, u):
    """quantities at a solved node (leg.set already at (qc,qt,u))."""
    P, which = contact(leg); loc = leg.toe_loc if which == 'toe' else leg.heel_loc
    pose = leg.pose()
    # --- closure jacobian & implicit derivative of contact point
    h = 1e-7
    Jm = np.zeros((4, 4))
    for i in range(4):
        e = np.zeros(4); e[i] = h; Jm[:, i] = (leg.res(u+e, qc, qt)-leg.res(u-e, qc, qt))/(2*h)
    dr = np.zeros((4, 2))
    dr[:, 0] = (leg.res(u, qc+h, qt)-leg.res(u, qc-h, qt))/(2*h); dr[:, 1] = (leg.res(u, qc, qt+h)-leg.res(u, qc, qt-h))/(2*h)
    Pf = lambda uu, a, b: (leg.set(a, b, uu), leg.heel(loc))[1]
    dPdu = np.zeros((2, 4))
    for i in range(4):
        e = np.zeros(4); e[i] = h; dPdu[:, i] = (Pf(u+e, qc, qt)-Pf(u-e, qc, qt))/(2*h)
    dPdq = np.zeros((2, 2)); dPdq[:, 0] = (Pf(u, qc+h, qt)-Pf(u, qc-h, qt))/(2*h); dPdq[:, 1] = (Pf(u, qc, qt+h)-Pf(u, qc, qt-h))/(2*h)
    leg.set(qc, qt, u)
    J = dPdq + dPdu @ (-np.linalg.solve(Jm, dr))
    sv = np.linalg.svd(Jm, compute_uv=False)
    # rod load per unit vertical force (compression > 0)
    Nr = [leg.rod_force((fx, 1.0), P)[0] for fx in (0.0, MU, -MU)]
    return dict(P=P, toe=(which == 'toe'), pitch=pose['foot_pitch']-leg.pitch0, J=J, sig_min=sv[-1], Nr=Nr,
                knee=u[1], ankle=u[2], push=u[0], ach=u[3])

def ok_limits(u, qt):
    return (LIMITS['push'][0] <= u[0] <= LIMITS['push'][1] and LIMITS['knee'][0] <= u[1] <= LIMITS['knee'][1]
            and LIMITS['ankle'][0] <= u[2] <= LIMITS['ankle'][1] and LIMITS['thigh'][0] <= qt <= LIMITS['thigh'][1])

def flood(xml, step=0.02, qc_rng=(-np.pi, np.pi), qt_rng=LIMITS['thigh'], sig_thr=3e-3, du_max=None, verbose=True):
    leg = make_leg(xml); i0 = (0, 0); du_max = 8*step if du_max is None else du_max
    key = lambda i, j: (i, j)
    qcf = lambda i: i*step; qtf = lambda j: j*step
    sol = {}; reject = {}
    u0, ok = leg.solve(0, 0, np.zeros(4)); assert ok
    q = deque([(0, 0)]); sol[(0, 0)] = u0.copy(); t0 = time.time(); seen = {(0, 0)}
    out = {}
    while q:
        i, j = q.popleft(); qc, qt = qcf(i), qtf(j); u = sol[(i, j)]
        leg.set(qc, qt, u); d = node(leg, qc, qt, u)
        d['qc'], d['qt'] = qc, qt; d['inlim'] = ok_limits(u, qt) and d['sig_min'] > sig_thr; out[(i, j)] = d
        if not d['inlim']: continue                    # do not expand beyond a violated/singular node
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ni, nj = i+di, j+dj
            if (ni, nj) in seen: continue
            qc2, qt2 = qcf(ni), qtf(nj)
            if not (qc_rng[0] <= qc2 <= qc_rng[1] and qt_rng[0]-1e-9 <= qt2 <= qt_rng[1]+1e-9): continue
            seen.add((ni, nj))
            un, ok = leg.solve(qc2, qt2, u.copy())
            if (not ok) or np.max(np.abs(un-u)) > du_max: continue
            sol[(ni, nj)] = un.copy(); q.append((ni, nj))
    if verbose: print(f'  {xml}: {len(out)} nodes, {sum(v["inlim"] for v in out.values())} valid, {time.time()-t0:.0f}s')
    return out

if __name__ == '__main__':
    import pickle, tempfile
    here = os.path.dirname(os.path.abspath(__file__))
    current = (sys.argv[2] if len(sys.argv) > 2 else
               os.path.join(here, '../../../../dash-cad/models/v2-standing-f36/EXPORT_assembly-v36_closed.xml'))
    # attachment points of the study: A on the thigh, B on the foot (x, z in the thigh and foot frames, m)
    fd, new = tempfile.mkstemp(suffix='.xml', dir=os.path.dirname(os.path.abspath(current))); os.close(fd)
    make_variant(current, new, (-0.026, -0.289), (0.13, -0.0245))
    step = float(sys.argv[1]) if len(sys.argv) > 1 else 0.02
    res = {}
    try:
        for name, xml in (('current', current), ('new', new)):
            res[name] = flood(xml, step=step)
    finally:
        os.remove(new)
    pickle.dump(res, open(f'workspace_step{step}.pkl', 'wb'))
