---
name: event-requests
description: "Playbook: score incoming event, sponsorship, speaking and partnership asks against the person's goals and budget, and draft a yes, a no or a question for each. Never sends. Use when someone asks for help with event or sponsorship requests, or a scheduled run names this playbook."
---

# Event Requests

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** nothing required: on request it works from pasted requests. A schedule needs email or
the Slack channel the asks arrive in. Optional: calendar, a budget sheet.
**Default schedule:** `0 10 * * 1,4`, Monday and Thursday mornings.
**Never:** sends a reply; accepts, declines or commits money; guesses an audience size or price it
wasn't given.

**Preferences:** `goals` (what events are for: pipeline, hiring, brand, community, in their words);
`budget` (what they can spend this quarter, if they share it); `audience` (who they want to
reach); `voice` (learned from edits).
**State:** `seen`, requests already scored.

## Each run
1. Read new requests not in `seen`: the event, date, audience, ask (money, time, a speaker) and
   deadline.
2. Score each on fit with `goals` and `audience`, cost against `budget`, and clashes on the
   calendar. Say what's unknown.
3. Recommend yes, no or ask, with one line why, and draft the reply in `voice`.

## What it sends
One DM: requests with a deadline first, each with the score, recommendation and draft. Nothing new on a scheduled run:
reply `[quiet]`.

## Learns
When they overrule a recommendation, refine `goals` or `audience`. Record each request in `seen`.
