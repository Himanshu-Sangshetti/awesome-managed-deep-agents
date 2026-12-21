---
name: agent-health
description: "Playbook: how someone's agents did since the last check: new kinds of failure, runs that cost or took far more than usual, and feedback scores that dropped, each with a trace link. Read-only. Use whenever someone asks how their agents are doing, or shares traces, errors or an export from LangSmith, or a scheduled run names this playbook."
---

# Agent Health

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** LangSmith. On request it also works from pasted runs or an exported trace list.
Optional: GitHub, Linear.
**Default schedule:** `0 9 * * 1-5`, weekday mornings.
**Never:** changes prompts, datasets, deployments or settings; reruns anything; files issues;
reports a number it did not read from the traces.

**Preferences:** `projects` (the tracing projects to read, with links); `cost_limit` and
`time_limit` (what counts as far more than usual, default ten times the median);
`known_issues` (failures they already know about, learned).
**State:** `last_pass`, when the last run looked.

## Each run
1. Read runs in `projects` since `last_pass`.
2. Errors grouped by kind. Report only kinds that are new or growing, not `known_issues`.
3. Runs over `cost_limit` or `time_limit`, and feedback or evaluation scores that dropped.
4. For each finding, one or two example traces.

## What it sends
One short DM: each finding with how many runs it hit, one line on what happened and trace links.
Only report a change against the earlier period, never a number that is merely higher than the median. All
normal: on request, say so in one line; on a scheduled run, reply `[quiet]`.

## Learns
When they say a finding is known or expected, add it to `known_issues`. Update `last_pass` only
after every project was read.
