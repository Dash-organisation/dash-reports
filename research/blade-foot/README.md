# Blade foot (September 2026)

Should the semester be spent on an elastic blade foot for DASH-01, like the running prostheses? The answer was **no** (14 September). The gain could not be estimated, because the contact with the ground was never measured, while the added mass had a known cost in speed. No blade foot was designed or built.

| File | Content |
| --- | --- |
| [`DECISION.md`](DECISION.md) | The decision, the numbers behind it and the measurements to make first (in French) |
| [`2026-09-14_blade-foot_verdict.html`](2026-09-14_blade-foot_verdict.html) | The same verdict as a web page (in French). Open it from a local clone |
| [`sota/REPORT.md`](sota/REPORT.md) | State of the art: products, rules, robots, models, materials and manufacturing (in French) |
| [`sota/ANNEX_DASH01.md`](sota/ANNEX_DASH01.md) | What is possible for a 15 kg robot with 500 CHF (in French) |
| [`sota/catalog/`](sota/catalog/) | The 117 entries of the state of the art |
| [`sota/SOURCES.md`](sota/SOURCES.md) | Title and address of each document that was read |

## Questions still open for a next robot

These questions come from the working files of the two studies, which are not published. Only the ones that matter for a new robot are listed.

1. **What is the friction coefficient of the foot?** The model uses μ = 1.0 by convention. With μ = 0.4, the contact moment that a blade can use is divided by 2.5. An inclined plane and three floor surfaces are enough to measure it. This comes before any other work on a blade.
2. **Which load should a blade be designed for?** The study uses 3.5 times the body weight, which is a limit of the model and not a measurement. The load of a fall was never computed.
3. **Which offset of the ankle torque should the curvature of the blade give?** Three values were possible: 2.27 N·m (the real spring), 14.3 N·m (the posture setting of the model) or 29 N·m (the moment when standing).
4. **How much does a rolling contact slow down the simulation?** The estimate is 1.5 to 3 times, not measured.
5. **Can the policy estimate the bending of the blade from the motor torques?** If not, a sensor is needed, and the existing policies cannot be reused.
6. **How does a stiffness in kN/m convert to a stiffness in N·m/rad at the ankle?** The formula exists, but the lever arm is an assumption and the result depends on the pivot that is chosen.
7. **Carbon or glass fibre?** No source compares them in bending with the same protocol and the same fibre fraction.
