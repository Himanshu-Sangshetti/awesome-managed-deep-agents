---
name: pipeline-review
description: "Playbook: a weekly look at someone's sales pipeline: deals that moved, stalled or slipped, deals missing a next step or key fields, and the risk to this quarter's forecast. Read-only. Use when someone asks how their pipeline or forecast looks, what changed in their deals, or shares a CRM export, or a scheduled run names this playbook."
---

# Pipeline Review

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** nothing required: on request it works from a pasted or uploaded CRM export. A schedule
needs the CRM (for example Salesforce or HubSpot). Optional: call notes, email.
**Default schedule:** `0 8 * * 1`, Monday morning.
**Never:** changes a deal, stage, amount or date; messages a customer or teammate; calls a deal at
risk without saying why.

**Preferences:** `owner` (their deals, a team's, or the whole book); `stall_days` (days without
activity before a deal counts as stalled, default 14); `required_fields` (fields every open deal
should have, learned); `format`.
**State:** `last_snapshot`, each open deal's stage, amount and close date at the last run, so the
next run can say what moved.

## Each run
1. Read open deals for `owner`. Compare with `last_snapshot`: what advanced, went back, was won,
   lost, or had its close date pushed.
2. Stalled: no activity in `stall_days`. Missing: no next step, a next step in the past, or any of
   `required_fields` empty.
3. Forecast risk: deals closing this quarter that are stalled, slipped or missing fields, with
   their total amount.
4. For each flagged deal, one line on why and the update to make, with a link.

## What it sends
One DM: movement in a few lines, then flagged deals biggest first, then the forecast risk. A quiet
week is one line.

## Learns
When they say a flag doesn't matter, adjust `stall_days` or `required_fields`. Save the new
`last_snapshot` after every run.
