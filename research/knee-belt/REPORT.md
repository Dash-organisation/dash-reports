> **Status (added 2026-12-18):** designed on paper only; nothing was built or tested. It is the basis of the DASH-02 study.
> **Date of the study:** 2026-09-25. **Language:** English.
> **Where things are now:** The robot model used is [`walk_mit/model/dash01.xml`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/model/dash01.xml) in `nathmo/running_robot`. The scripts are in [`calc/`](calc/). The comparison for DASH-02 is in [`2026-12-04_dash02_knee-cam-vs-belt.md`](2026-12-04_dash02_knee-cam-vs-belt.md).

# DASH-01 — Belt-driven knee: feasibility study

Web version: [`2026-09-25_knee-belt_feasibility.html`](2026-09-25_knee-belt_feasibility.html)

Date: 2026-09-25 · Branch: `research/blade-foot` · Status of everything below: **designed on paper only**. Nothing has been built or tested.

Question (from the project lead): can the knee pushrod (4-bar) be replaced by a timing belt, with the knee motor stacked coaxially on the hip-pitch axis to enlarge the workspace? What belt, what to watch, does it survive walking and running?

## 1. Verdict

**Yes, a belt is usable, with conditions.** It removes the 4-bar singularities and the pose-dependent ratio. The belt is not the component that limits running. Five conditions:

1. Size the belt for the **motor's measured peak torque at stall**, not the average: 144.5 N·m (Morand 2026, Table 3.1). A Gates Poly Chain GT Carbon **8MGT, 21 mm wide, 40-groove sprockets (PD 101.9 mm), 1:1** runs at 64 % of its catalogue rating at that peak. A 36 mm belt gives extra margin.
2. **Structure and bearings carry a permanent preload.** Pretension is about 0.7–1.5 kN per span, so the knee and hip shafts carry about 1.5–3 kN radial even at rest. The thigh becomes a compression member. The current 3D-printed parts and iglidur plain bearings are not adequate for that.
3. **Use a fixed (screw-set) idler, never a spring tensioner.** Torque reverses on every step (Katz 2019, Mini Cheetah).
4. **Fit an absolute encoder at the knee.** A tooth jump silently shifts the knee zero, and the motor encoder cannot see it.
5. **Put a soft end stop on the knee side.** A rigid stop that halts the rotor through the belt makes a shock of about 86 N·m on top of the drive torque (20 rad/s stopped in 5 ms, reflected rotor inertia 0.0216 kg·m²).

The belt is the right tool if the goal is **workspace and a constant ratio**. It does **not** reduce leg inertia much, because both sagittal motors already sit on the body today.

## 2. What the belt replaces (current design, sourced)

| item | value | source |
|---|---|---|
| knee transmission | 4-bar: cam 120 mm, pushrod 389 mm (thesis) / 398 mm (plant), shin anchor 68.5 mm (thesis) / 71.1 mm (plant) | Aebi 2026 §3.3, Table 3.1; `walk_mit/model/dash01.xml` |
| cam axis → thigh axis | 250 mm | Aebi Table 3.1 (l1); plant |
| thigh (hip → knee) | 350 mm | Aebi Table 3.1 (l4,a); plant |
| drive motors | CubeMars AKE90-8, 8:1, peak measured 144.5 N·m, cont. 55 N·m, no-load 22 rad/s, reflected armature 0.0216 kg·m² | Morand 2026 Table 3.1 |
| measured safe (cam, thigh) band | 11.0 % (L) / 9.4 % (R) of its bounding box | Morand §3.4.1 |
| toe force anisotropy at standing pose | ≈ 19:1 (vertical : fore-aft) | Morand §3.6.1 |
| speed ceiling | ≈ 6 m/s, torque- and inertia-bound, not voltage-bound | Morand §3.6, Table 3.6 |
| pushrod + cam mass | 71 g + 66 g per leg | Morand Table 3.1 |

The two sources disagree on the pushrod length (389 vs 398 mm) and the anchor (68.5 vs 71.1 mm). The plant is what the RL was trained on, so the calculations below use the plant.

### 4-bar ratio, computed from the plant (`calc/fourbar.py`)

N = dφ_cam/dψ_knee (thigh held), so τ_knee = N · τ_cam.

- Standing pose (keyframe `stand`): **N = 0.47**. The knee receives only 47 % of the cam torque, about 68 N·m of the 144.5 N·m available, and turns 2.1× faster than the cam.
- Over the (cam ±1.5, thigh ±1.047 rad) grid: median |N| = 0.80, 5th–95th percentile = **0.27–8.4**. The high end is the singularity Aebi flags in §3.5.
- Cross-check: the solved standing knee angle, 0.233 rad, matches the plant keyframe, 0.230 rad.

A 1:1 belt makes N = 1 everywhere. At stance that means about 2.1× more knee torque and 2.1× less knee speed than today.

## 3. Loads the belt must carry

- **Upper bound = drive capability.** A quasi-direct-drive motor saturates at its current limit, so the belt torque ≤ τ_motor,peak + J_rotor·α. Design value: **144.5 N·m** plus a transient term.
- **What the RL gait asked for** (motor side, through the 4-bar; `results/torque_budget_m5_stiff.txt`): cam RMS 46–54 N·m, P95 94–100 N·m, peak 126–144.5 N·m (saturating). Static standing: 36–41 N·m peak.
- **Knee torque from ground force** (`calc/lever.py`, vertical GRF at toe, body 15.14 kg): the knee lever arm ranges from about 30 mm to about 300 mm over plausible stance poses. That gives:
  - walking, about 1–1.2 BW: roughly 5–45 N·m;
  - running, 2.5–3.5 BW (Morand clips at 3.5 BW): roughly 15–150 N·m. The upper end saturates the motor anyway.
- **Transient/inertial:** reflected rotor 0.0216 kg·m²; shin + foot about the knee **0.111 kg·m²** (plant, `calc/inertia.py`). A rigid knee stop hit at 20 rad/s over 5 ms puts 86 N·m through the belt from rotor deceleration alone. Stopping the shin with a motor-side stop would be worse (0.111 vs 0.0216 kg·m²). Hence: soft stops on the knee side, plus software limits.
- **Falls/crashes:** the belt is the weakest link and will ratchet before the motor breaks. That is acceptable only with a knee absolute encoder.

## 4. Belt characteristics

### Candidate sizing, 1:1 drive, design torque 144.5 N·m

Catalogue ratings are at the lowest tabulated speed (88 rpm). Below that, Gates asks for its Design Flex Pro tool (NOT DOCUMENTED here). The Gates ratings are continuous-duty, long-life values.

| belt | sprockets (PD) | rated torque @ 88 rpm | effective pull F_U at 144.5 N·m | peak / rated | note |
|---|---|---|---|---|---|
| Gates 8MGT-12 | 45 gr (114.6 mm) | 150 N·m | 2.52 kN | 0.97 | no margin, rejected |
| Gates 8MGT-21 | 30 gr (76.4 mm) | 158 N·m | 3.78 kN | 0.92 | too tight |
| **Gates 8MGT-21** | **40 gr (101.9 mm)** | **227 N·m** | **2.84 kN** | **0.64** | **recommended baseline** |
| Gates 8MGT-36 | 30 gr (76.4 mm) | 271 N·m | 3.78 kN | 0.53 | smaller pulley, wider stack |
| Gates 8MGT-36 | 40 gr (101.9 mm) | 390 N·m | 2.84 kN | 0.37 | high margin, heavier |
| Gates 14MGT-20 | 28 gr (124.8 mm) | 463 N·m | 2.32 kN | 0.31 | oversized |
| BRECOFLEX AT10, 32 mm steel | 32 T (101.9 mm) | tooth shear 171 N·m (z_e = 12, n = 0) | 2.84 kN (+1.42 kN pretension = 4.26 of 4.75 kN allowed) | 0.85 | heavier (0.18 kg/m), tensile near limit |

Sources: Gates Poly Chain GT Carbon Drive Design Manual (8MGT rating tables, pp. 46–53; 14MGT pp. 54–63); BRECO/BRECOFLEX catalogue (AT10 data page; safety-factor and pretension chapters).

Torque from rated hp: T = hp·745.7 / (88·2π/60).

**Recommended baseline spec**

- Gates Poly Chain GT Carbon, 8MGT pitch, 21 mm wide (36 mm if the bench test shows ratcheting margin is short).
- Sprockets 40 grooves, PD 101.9 mm, 1:1, aluminium, flanged on one sprocket. Minimum listed small sprocket is 22 grooves.
- Belt length: 8MGT-1000 (125 T) gives C = 340 mm; 8MGT-1040 (130 T) gives C = 360 mm. C must be chosen with the thigh length, which is a free parameter for gen 2 (Aebi §3.3).
- Belt mass: about 0.10 kg for a 21 mm × 1.04 m loop. This is derived from Gates' 4.7 g/m sonic-meter unit weight for 8 mm pitch, read here as per mm of width; confirm with the Gates datasheet.
- Pretension: BRECO's rule for two-shaft drives with 60–150 belt teeth is F_V = ½ F_U per span, which gives about 1.4 kN. Gates' Formula 14 (T_st = 20·HP + M·S²) is built for rated speed and gives only about 0.2 kN near stall, so it is not usable here. Start at 0.7–1.5 kN per span and set the final value on the bench against tooth jumping.
- Teeth in mesh ≥ 6 and wrap ≥ 60° on each loaded sprocket (Gates engineering §14); at 1:1 with 180° wrap, 20 teeth are in mesh.
- Ratio as a design variable: belt tension = τ_motor / r_hip-pulley. A larger hip pulley (speed-up) lowers tension and knee torque and raises knee speed. The ratio should be swept in Morand's envelope tool rather than fixed at 1.

### Sanity check against a proven design

Mini Cheetah (Katz 2019 blog) drives its knee from the shoulder with a Gates 5MGT-535-09 (5 mm pitch, 9 mm wide), 18:28 sprockets and set-screw roller tensioners. Katz reports "no belt-skipping or breaking problems". Taking its actuator peak as about 17 N·m (general knowledge, not verified here), its belt pull is about 132 N per mm of width. The recommended DASH-01 drive gives about 135 N per mm. Both are the same order, with DASH-01 on a larger pitch.

### Stiffness and dynamics (estimate)

Gates does not publish the Poly Chain Carbon tensile modulus (NOT DOCUMENTED; the manual refers to Gates Product Application). As a proxy I used BRECO AT10 steel cord: C_spec = 1.37·10⁶ N for 32 mm, and about 0.9·10⁶ N was taken for 21 mm. Span 350 mm, r = 50.9 mm:

| case | k_θ (N·m/rad) | knee wind-up at 144.5 N·m | at toe (0.59 m) | shin mode (I = 0.111 kg·m²) |
|---|---|---|---|---|
| 21 mm, one span taut | ≈ 6.7·10³ | 1.2° | 13 mm | ≈ 39 Hz |
| 21 mm, both spans taut | ≈ 13·10³ | 0.6° | 6 mm | ≈ 55 Hz |
| 32 mm, both spans taut | ≈ 20·10³ | 0.4° | 4 mm | ≈ 68 Hz |

This is the cord only. Tooth deflection adds compliance: Gates calls it "the most difficult to quantify" and recommends a prototype test. So treat these as upper bounds on stiffness, with an uncertainty of about 2×.

Even so, the belt is still about 30–100× stiffer than the position loop used in simulation (kp = 200 N·m/rad). The 40–70 Hz shin mode sits in the impact band and is non-collocated with the motor encoder, which is one more reason for a knee encoder.

## 5. What to watch (checklist)

1. **Ratcheting (tooth jump)** is the main failure mode. It comes from insufficient pretension or insufficient structural stiffness. Gates §14 (self-generated tension) warns that jumping produces large instantaneous shaft-separation forces.
2. **Permanent preload, about 1.5–3 kN on the shafts.** The thigh must be metal or CFRP tube, and the knee and hip need rolling bearings. Iglidur J journal bearings (Aebi §4.2) and PETG/PC-CF prints (Aebi §5.1) are not adequate.
3. **Tensioner:** fixed, eccentric or slotted-axis. Not a spring (Katz; BRECO: "not spring-loaded" for fixed centres).
4. **Alignment and wobble:** coplanar sprockets, a rigid frame, and a flange on one sprocket. A thigh twisting under load (Aebi §5.3 already reports torsion problems on l5) misaligns the belt.
5. **Knee absolute encoder**, used to detect a skip and re-zero.
6. **End stops:** soft stops on the knee side, and software joint limits before them.
7. **Contamination:** a running robot kicks up grit, and grit in the grooves wears the teeth (Gates, adverse environments). Enclose the belt in the thigh.
8. **Hip width:** stacking two AKE90-8 coaxially increases the lateral offset of the leg. Hip roll is already saturating in the RL budget (hip_roll_R 100 % peak, 9.7 % saturation duty), so this must be checked before committing. The AKE90-8 axial length is NOT DOCUMENTED in the repo; take it from the CubeMars drawing.
9. **Body inertia:** moving the knee motor (1.4 kg) from 250 mm behind the thigh axis onto it lowers chassis pitch inertia. Aebi §5.3 already says it is "potentially too small".
10. **Knee speed:** at 1:1 the knee is capped at the motor's 22 rad/s. The current 4-bar gives about 46 rad/s at stance. The RL gait already exceeded joint speed ×2 in simulation (Morand §5.4), so the ratio must be checked against a speed-limited simulation.
11. **Kinematic coupling:** with the knee motor's stator on the body, q_knee = φ_knee-motor − θ_thigh at 1:1. The coupling is linear and constant, which is much simpler than the 4-bar. The thigh motor sees only the moment of the ground force about the hip minus the moment about the knee.
12. **Simulation:** replace the `<connect>` loop in `dash01.xml` with a fixed tendon or joint coupling, plus a series spring for belt compliance. Enforce motor velocity limits in the plant, which Morand §6.1 says are missing today.

## 6. Walking vs running

- **Walking:** knee demand of about 5–45 N·m. That is 20 % or less of the belt rating, so the belt is comfortably adequate.
- **Running to the ≈ 6 m/s ceiling:** the belt sees whatever the motor gives, up to 144.5 N·m. With the recommended belt, that is 64 % of the continuous catalogue rating at peak. At research-robot duty (a few ×10⁴–10⁵ load cycles), belt fatigue is unlikely to limit. Ratcheting and the structure are the risks.
- **Pushing further (bigger motors, more torque):** belt capacity scales with width and sprocket diameter (36 mm, or 14MGT). The limit then moves to shaft loads and structure mass.

## 7. Alternatives, briefly

- **Keep the 4-bar and optimise its geometry.** Morand §6.2.2 ranks this as the cheapest lever. It keeps the pose-dependent ratio and a restricted ROM.
- **Roller chain.** Stoch-3 drives its knee by chain (arXiv 2503.14255). It is stronger per width and tolerates misalignment and grit worse. It needs lubrication and is heavier. No numbers were pulled for it in this study.
- **Cable/capstan (Dyneema or steel).** Zero backlash and no teeth to jump, but it needs a termination design. Not researched in this pass.

## 8. Validation plan (before any redesign commitment)

1. **Bench ratchet test:** lock the knee sprocket, ramp motor torque to 144.5 N·m at 3 pretension levels, and record the jump torque and wind-up (motor encoder vs knee encoder).
2. **Stiffness and backlash:** hysteresis loop ±144.5 N·m. This gives k_θ and backlash, and fills the NOT DOCUMENTED modulus.
3. **Drop test** of one leg on a rig, with a knee encoder, for 10³ impacts.
4. **Simulation:** belt plant variant, ratio sweep 0.7–1.4 in Morand's envelope tool, with velocity limits enforced.

## 9. NOT DOCUMENTED / to measure

- Poly Chain GT Carbon tensile modulus, and tooth stiffness → Gates Product Application, or bench test 2.
- Ratchet torque vs pretension for 8MGT-21 at 1:1, C ≈ 350 mm → bench test 1.
- AKE90-8 axial length and mounting → CubeMars drawing.
- Real knee speed demand at target gait → simulation with velocity limits.
- Cheetah 3 knee transmission: not verified here.

## Sources

- Morand 2026, MSc thesis (not published): Table 3.1, §3.3, §3.4.1, §3.6, §3.6.1, §3.6.2, §5.4, §6.1–6.2.
- Aebi 2026, MSc thesis (not published): §2.3.6, §3.3, Table 3.1, §3.5, §4.2, §5.1, §5.3.
- Plant [`walk_mit/model/dash01.xml`](https://github.com/nathmo/running_robot/blob/f4d2cae/walk_mit/model/dash01.xml) (geometry, `stand` keyframe, actuators) and [`results/torque_budget_m5_stiff.txt`](https://github.com/nathmo/running_robot/blob/f4d2cae/results/torque_budget_m5_stiff.txt), both in `nathmo/running_robot`.
- Gates, *Poly Chain GT Carbon Drive Design Manual*: https://assets.ctfassets.net/qp8rp917jhxs/2rHNW8hhHVX9qrFbHsm2Nl/0df495fda9d7da349682a0d752309a85/Gates_PolyChainGTCarbon_manual_5_12.pdf
- BRECO/BRECOFLEX timing belt catalogue: https://whm.net/wp-content/uploads/2023/09/breco-brecoflex-timing-belts_en_whm.pdf
- B. Katz, "Building all the robots" (2019): https://build-its-inprogress.blogspot.com/2019/11/building-all-robots.html ; "Mini Cheetah at ICRA" (2019): https://build-its-inprogress.blogspot.com/2019/06/mini-cheetah-at-icra.html
- Stoch-3 chain-driven knee: https://arxiv.org/html/2503.14255
- Grimminger et al., ODRI/Solo (AT3 two-stage belt, 9:1): https://arxiv.org/pdf/1910.00093
- Jiang, Zhang, Tsagarakis, "Modelling and Compensation for Transmission Error of Timing Belt in Legged Robots", ROBIO 2023: https://ieeexplore.ieee.org/document/10354989/ (abstract only)
