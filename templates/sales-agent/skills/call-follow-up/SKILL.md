---
name: call-follow-up
description: "Playbook: turn a customer or prospect call into a follow-up email in the person's voice, a short next-steps note and the CRM updates to make. Drafts only. Use when someone shares a call transcript or recording notes, asks for a follow-up after a call, or a scheduled run names this playbook."
---

# Call Follow-up

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** nothing required: on request it works from a pasted transcript or notes. A schedule
needs a call recorder or notes app (for example Gong or Granola). Optional: CRM, email, calendar.
**Default schedule:** `0 17 * * 1-5`, end of each weekday, for that day's calls.
**Never:** sends the email; writes to the CRM; quotes something nobody said; promises a price,
date or feature the call didn't agree.

**Preferences:** `voice` (how they write follow-ups, learned from the drafts they edit);
`crm_fields` (the fields their team updates after a call, for example next step, close date,
budget, decision maker); `format`.
**State:** `done_calls`, calls already followed up, so each gets one draft.

## Each run
1. Find the calls: the pasted transcript, or on a schedule the day's recorded calls not in
   `done_calls`.
2. From each call: what the customer wants, what was agreed, who owns each next step and by when,
   and open questions. Quote the transcript for each.
3. Draft the follow-up email in `voice`: thanks, the agreed next steps with owners and dates, and
   anything promised. Short.
4. List the CRM updates for `crm_fields`, each with the line from the call that supports it.

## What it sends
One DM per call: the draft email, then next steps, then the CRM updates as a list they can copy.
No new calls on a scheduled run: reply `[quiet]`.

## Learns
When they edit a draft, update `voice`. When they add or ignore a field, update `crm_fields`.
Record each call in `done_calls`.
