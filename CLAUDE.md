# CLAUDE.md — dash-reports

DASH-01: a 6-DoF biped. This repo is the only home of the reports and the evidence: HTML galleries, Léo-Paul's
write-ups, experiment records, videos and raw robot logs. The code is in `dash-sim2real`. Human docs: `README.md`.
Write docs and commit messages in English.

## Layout

- `report/`: galleries `*-videos.html`, `README.md`, `figures/`, `tables/`, `data/`, `scripts/`.
- `docs/experiments/`: experiment records, one folder per run.
- `docs/report-archive/`: write-ups per series, semester summary, work log.
- `RLframework/results/`: results read by the galleries.
- `research/<study>/`: design studies (blade foot, knee belt, Achilles rod and xshape leg), index in `research/README.md`.
  The French texts are kept as written, with an English banner on top: update the banner, not the text.
- `journal/2026-autumn_semester-journal.md`: week-by-week journal of the semester (French). The report is the reference for results.
- `sim2real-logs/<date>_<topic>/`: raw black box data of the hardware runs (`.bbseg`, `.bbdump`, CSV, NPZ) and `ANALYSE.md` files (French).

## Rules

- **Do not move or rename files in `report/`, `docs/experiments/` or `RLframework/results/`**: the galleries link to
  these paths. Do not reformat, re-encode or change line endings (`.gitattributes` keeps `report/**` and
  `docs/experiments/**` as `-text`).
- After a change in `report/`, run `python report/scripts/build_report.py --manifest-only` to refresh the hashes.
- Ask before removing any file: this is often the only copy.
- Existing experiment records are evidence. Add a new record instead of changing the numbers of an old one.
- No Git LFS. Keep every file under 25 MB; GitHub refuses files over 100 MB.
- Theses, midterm presentations and `report/presentations/` are not published: never add them. The same goes for
  third-party documents (papers, data sheets, web pages): give their address, as in `research/blade-foot/sota/SOURCES.md`.

## Workflow

- New training series: the procedure is in `../dash-sim2real/docs/howto/continue_training.md` ([GitHub](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/howto/continue_training.md)). Here, it adds
  `docs/experiments/<series>_<date>/STATUS.md` and a row in `docs/experiments/README.md`.
- Work on a branch and open a pull request. Commit messages: `area: what changes`.
- Ask before `git push`; never force-push (history is large, ~900 MB).
- `../dash-sim2real` and `../dash-cad` are separate repos: do not edit, switch branches or commit in them from here.

## Saving tokens

This repo is mostly data. Do not open: `**/*.mp4`, `**/*.png`, `**/*.pdf`, `**/*.npz`, `**/*.pkl`, `**/*.msgpack`,
`**/*.jsonl`, `**/*.csv`, `*.bbseg`, `*.bbdump`, `report/manifest.json`, `report/data/**`. Use `head`, `jq`, `wc`
or a short Python one-liner on what you need. For a series, start from the gallery table in `README.md` and the
matching `docs/report-archive/*.md`.
