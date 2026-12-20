# dash-reports

Reports, galleries, videos and heavy data of the DASH-01 project. The code is in [`dash-sim2real`](https://github.com/Dash-organisation/dash-sim2real).

This repo is the only home of the reports, the experiment records and the raw robot logs. New ones are written here directly. Until December 2026 it was a mirror of `dash-sim2real`, which no longer holds these folders.

The `report/`, `docs/experiments/` and `RLframework/results/` paths are the same as in the old repo (DASH-01@3574ddd). Do not move them: the HTML galleries link into these three folders, and `report/manifest.json` lists the hash of every file in `report/`. After a change in `report/`, refresh it with `python report/scripts/build_report.py --manifest-only`.

Some of the scripts in `report/scripts/` replay policies or record videos, so they import `BalanceRL/` or `RLframework/` and expect the code next to `report/`. To run one again, check out the tag `stand08-training-2026-12-13` of `dash-sim2real`, which holds both. The tools in `dash-sim2real` that write reports or records write into this repo, in a clone next to theirs (`../dash-reports`, or the folder given by `DASH_REPORTS_DIR`).

To add the results of a new training series, follow [Continuing the training work](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/howto/continue_training.md) in `dash-sim2real`.

## Galleries by series

Open the `.html` files from a local clone, in the browser. The entries link to `dash-sim2real/docs/rl/EXPERIMENTS.md`.

| Series | Gallery | Entry |
| --- | --- | --- |
| STOP-01 to 06 | [`report/index.html`](report/index.html) | [STOP-01 to 06](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#stop-01-to-06) |
| Transfer of Nathann's policy to CAD-v2 | [`report/policy-transfer01-videos.html`](report/policy-transfer01-videos.html) | — |
| GAIT-04 to 11 | [04](report/gait04-videos.html), [06](report/gait06-videos.html), [07](report/gait07-videos.html), [08](report/gait08-videos.html), [09](report/gait09-videos.html), [11](report/gait11-videos.html), [flat-feet](report/flatfeet-videos.html) | [GAIT-01 to 11](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#gait-01-to-11) |
| WALK-01 | [videos](report/walk01-videos.html), [CPU previews](report/walk01-cpu-previews.html), [diagnostics](report/walk01-diagnostics.html) | [SPEED-01, WALK-01](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#speed-01-walk-01) |
| CLEARANCE-01/02 | [01](report/clearance01-videos.html), [02](report/clearance02-videos.html) | [CLEARANCE-01/02](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#clearance-0102) |
| STAND-03 | [`report/standing03-videos.html`](report/standing03-videos.html) | [STAND-03](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#stand-03) |
| STAND-04 (first policy on the robot, November) | [`report/standing04-videos.html`](report/standing04-videos.html) | [STAND-04](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#stand-04) |
| QUIET-01v2 | [`report/quiet01v2-videos.html`](report/quiet01v2-videos.html) | [QUIET-01 v1, v2](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#quiet-01-v1-v2) |
| QUIET-PUSH-01 | [`report/quiet-push01-videos.html`](report/quiet-push01-videos.html) | [QUIET-PUSH-01](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/rl/EXPERIMENTS.md#quiet-push-01) |

STAND-06, STAND-07 and STAND-08 have no gallery. STAND-08 is the policy that stood on the robot in December ([state of the robot tests](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/sim2real/README.md)). Their records are in [`docs/experiments/`](docs/experiments/) and their figures in [`report/figures/semester-2026/`](report/figures/semester-2026/).

Start from [`report/README.md`](report/README.md) for Léo-Paul's reports. His detailed write-ups and the work log are in [`docs/report-archive/`](docs/report-archive/).

## Other folders

| Folder | Contents |
| --- | --- |
| [`research/`](research/README.md) | design studies of the semester: blade foot, knee belt, Achilles rod and xshape leg. Each one starts with its decision |
| [`journal/`](journal/2026-autumn_semester-journal.md) | week-by-week journal of the autumn 2026 semester (in French) |
| `docs/experiments/` | experiment records, one folder per run: configuration, metrics, status, source manifest |
| `docs/report-archive/` | Léo-Paul's write-ups per series, semester summary and work log; `report_context/`: his notes of 14 December for writing the semester report |
| `RLframework/results/` | results read by the galleries |
| `sim2real-logs/` | raw robot data: black box and runs 3 to 9 (2026-11-17 to 11-20), plan C benches, motor benches of 2026-11-25 and 11-30, three videos of the simulated robot (2026-11-30), black box of the 2026-12-16 runs. Folders are named `<date>_<topic>`, like the ones in `dash-sim2real/docs/sim2real/logs/`, which hold the analyses (in French, with English summaries in the journals) |

This is a plain git repo, **without LFS**. No file is larger than 25 MB. We will move to LFS if the repo grows past 2 to 3 GB.

## What is not published

The theses, the documents collected for the studies in `research/`, the midterm presentations and Léo-Paul's `report/presentations/midterm-2026-10-29/` folder are not in this repo. The `report/scripts/*midterm*` scripts and `update_final_challenges.py` read that folder, so they do not work without it.

## License

[Mozilla Public License 2.0](LICENSE), the same as the old DASH-01 repo.
