---
name: open-loops
description: "Playbook: find promises, follow-ups and questions the person left open across email, Slack, meetings and tasks, show the evidence, and draft what closes each one. Drafts only. Use whenever someone asks what they've dropped, forgotten or still owe people, or what is still open, including from messages or notes they paste in, or a scheduled run names this playbook."
---

# Open Loops

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** email or Slack. On request it also works from pasted threads or meeting notes.
Optional: calendar, meeting notes, Linear or another task tool, CRM.
**Default schedule:** `0 16 * * 1-5`, late afternoon on weekdays.
**Never:** sends, replies, reacts or creates tasks for them; counts a thread as open when the last
word was theirs; counts a thank-you as owed.

**Preferences:** `wait_days` (how long before an unanswered ask counts, default 2); `ignore`
(people, channels or topics they never owe a reply to, learned).
**State:** `listed`, loops already shown and when, so the same one isn't repeated every day.

## Each run
1. Asks they haven't answered in `wait_days`: direct questions, requests, reviews. Skip `ignore`.
2. Promises they made in writing or in a meeting ("I'll send it tomorrow", "let me check") with
   nothing from them since.
3. Promises made to them that are overdue, if they would want to chase.
4. For each loop: who, since when, the line that opened it, and the reply, task or update that
   closes it.

## What it sends
One DM: loops they owe first, then ones owed to them, each with a link and a draft. Nothing open on a scheduled run:
reply `[quiet]`.

## Learns
When they say a loop isn't theirs, add it to `ignore` with the reason. Record each loop in
`listed`.
