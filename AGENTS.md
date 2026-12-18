# AGENTS.md — dash-reports

Instructions for AI coding assistants (Codex, Cursor, Copilot, ChatGPT, …). Claude Code reads `CLAUDE.md`; the
rules there apply to every assistant, so read it first.

## The essentials (full version in CLAUDE.md)

- Only home of the reports, experiment records and raw robot logs. The code is in `dash-sim2real`.
- Never move, rename or reformat files in `report/`, `docs/experiments/` or `RLframework/results/`, and ask before deleting:
  the galleries and `report/manifest.json` depend on exact paths and bytes.
- Design studies are in `research/` and the semester journal in `journal/`. Never add third-party documents there, only their address.
- Do not open videos, images, NPZ, JSONL, CSV or black-box logs whole.
- New training series: follow `docs/howto/continue_training.md` of `dash-sim2real` ([GitHub](https://github.com/Dash-organisation/dash-sim2real/blob/main/docs/howto/continue_training.md)).
- Work on a branch with a pull request. Ask before `git push`; never force-push.
