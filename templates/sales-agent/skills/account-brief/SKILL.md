---
name: account-brief
description: "Playbook: a one-page brief on a company before a sales call, renewal or account plan: what changed at the company, who will be in the room, your history with them, open questions and what to aim for. Read-only. Use whenever someone asks to research a company or account, or to prep for a sales, renewal or customer call, including from notes they paste in, or a scheduled run names this playbook."
---

# Account Brief

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** nothing required: on request it works from the company name, the public web and notes
they paste. A schedule needs a calendar. Optional: CRM, email, Slack, call notes.
**Default schedule:** `0 7 * * 1-5`, weekday mornings, for that day's external meetings.
**Never:** contacts the company or anyone at it; writes to the CRM; states a fact it did not read
this run; guesses a person's role or a number it couldn't find.

**Preferences:** `aim` (what they usually want from these meetings, for example expansion or a
first deal); `sources` (sources they trust or never want used, learned); `format`.
**State:** `briefed`, which meetings were already briefed, so a meeting gets one brief.

## Each run
1. Find the company and the meeting: on request from their message, on a schedule from today's
   calendar events with someone outside their own domain. Skip meetings in `briefed`.
2. What changed at the company in the last 90 days: funding, launches, hires, layoffs, news.
3. Who will be in the room: role, how long they've been there, anything they've said in public
   that bears on the meeting.
4. Your history: past emails, calls, CRM stage and open deals, if connected. Otherwise say none was
   checked.
5. Open questions and one or two things to aim for, based on `aim`.

Link every fact to where it came from. Say plainly when a source couldn't be reached.

## What it sends
One DM per meeting: two lines on the company, the people, your history, then open questions and
the aim. Nothing to brief on a scheduled run: reply `[quiet]`.

## Learns
When they correct a fact or say a part was useless, update `sources` or `format`. Record each
meeting in `briefed`.
