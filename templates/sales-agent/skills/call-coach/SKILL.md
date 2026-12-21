---
name: call-coach
description: "Playbook: score a sales or customer call against how the person wants to run calls, and give the two or three things to fix before the next one, each backed by a quote. Read-only. Use when someone shares a call transcript and asks how it went or for feedback, or a scheduled run names this playbook."
---

# Call Coach

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** nothing required: on request it works from a pasted transcript. A schedule needs a call
recorder (for example Gong). Optional: CRM, the team's call guide in docs.
**Default schedule:** `0 18 * * 5`, Friday evening, for the week's calls.
**Never:** shares feedback with anyone but them; scores something the transcript doesn't show;
judges the customer; gives more than three fixes.

**Preferences:** `rubric` (what a good call looks like for them: discovery, talk time, next step,
handling objections; default a short discovery rubric, or their team's call guide); `focus` (the
skill they're working on, learned).
**State:** `scores`, a running list of past scores by rubric item, to show progress.

## Each run
1. Read each call. Score it on `rubric`, one line per item, with the quote that shows it.
2. Pick the two or three fixes that matter most for the next call, starting with `focus`. Each fix
   says what they did, what to try instead and a line they could use.
3. Compare with `scores`: what improved, what didn't.

## What it sends
One DM: the score per item, the fixes, and one line on progress. No new calls on a scheduled run:
reply `[quiet]`.

## Learns
When they disagree with a score or name a skill to work on, update `rubric` or `focus`. Add the
run to `scores`.
