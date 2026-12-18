# Achilles rod and xshape leg (November 2026)

In the V2 leg, the Achilles rod pulled on the heel of the foot. The 3D-printed lug broke and the robot did not stand (28 October). This study compares that design with a rod that goes from the thigh to the front of the foot and works in compression.

## What was decided and built

- **2 November:** the team chose the new rod, called **xshape** because it crosses the leg. One of the documents below recommended the opposite: keep the V1 foot until the demonstration of 13 November, and continue V2 afterwards.
- **4 November:** the design that was built is the Fusion export **xshape v8**, described in the [`dash-cad` changelog](https://github.com/Dash-organisation/dash-cad/blob/main/CHANGELOG.md). The rod is attached to the thigh at (−24.5, ·, −290) mm and to the foot at (24, ·, −70) mm.
- **11 November:** the robot stood without any control. It stood with the STAND-08 policy on 9 December ([journal](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/journal/2026-12-09_journal.md)).

**The numbers of this study do not describe the robot that was built.** They were computed on the Fusion export v36, with a rod of 527 mm attached to the foot 13 cm ahead of the ankle. The rod of xshape v8 is 492 mm long and its foot is a new part. The calculations were not repeated on it.

## Contents

| File | Content |
| --- | --- |
| [`2026-11-02_achilles-compression_vs_heel.md`](2026-11-02_achilles-compression_vs_heel.md) | Force in the rod, workspace and buckling, rod at the heel against rod at the front (in French) |
| [`2026-11-02_foot-v2-vs-v1_decision.md`](2026-11-02_foot-v2-vs-v1_decision.md) | V1 foot or V2 foot before 13 November (in French) |
| [`2026-11-03_force-map_calibration.html`](2026-11-03_force-map_calibration.html) | Check of the force-map method against Morand Fig. 3.12 (in French) |
| `figures/fig1` to `fig4` | Workspace, rod load, force capability and ankle angle of the first document |
| [`figures/fig_force_maps_peak.png`](figures/fig_force_maps_peak.png) | Maximum force at the toe, V1 and adjusted V2, at the peak torque of 144.5 N·m |
| [`figures/fig_force_maps_cont.png`](figures/fig_force_maps_cont.png) | The same at the continuous torque of 55 N·m |
| [`code/`](code/) | `legkin.py` (kinematics and statics of the left leg) and `workspace.py` (workspace by flood fill) |

In the two force maps, "V2 adjusted" is a variant with the rod attached 0.20 m above the knee. It was not built. Both maps were drawn again for this repo from the same data. The peak map no longer has its first panel, which was a copy of Fig. 3.12 of Nathann Morand's thesis (not published).

## Running the code

`workspace.py` reads the v36 model from [`dash-cad/models/v2-standing-f36/`](https://github.com/Dash-organisation/dash-cad/tree/main/models/v2-standing-f36), in a clone of `dash-cad` next to `dash-reports`. Give the path of the XML file as second argument if it is elsewhere. The script writes a temporary model next to that file and removes it at the end.

```bash
cd research/achilles-xshape/code
pip install -r requirements.txt
python3 workspace.py 0.05      # coarse grid, a few seconds
python3 workspace.py 0.01      # grid used for the figures
```

The result is a `workspace_step<step>.pkl` file with one entry per reachable pose. The scripts that drew the figures are not published.
