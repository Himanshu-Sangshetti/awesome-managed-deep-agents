---
name: inbox-triage
description: "Playbook: sort new email into what needs the person, what can wait and what is only for their information, with a draft reply for the ones that need them. Never sends. Use whenever someone asks you to go through, sort, triage or answer their email, including emails they paste in, or a scheduled run names this playbook."
---

# Inbox Triage

Follow the playbooks skill to offer, adopt, change or stop this on a schedule.
Run it once on request without adopting anything.
Without the playbooks skill (in Claude Code, Codex or another coding agent), run it once and answer
in the chat: no schedule, DM or saved state.

**Needs:** email. On request it also works from pasted emails. Optional: calendar, Slack.
**Default schedule:** `0 8,13 * * 1-5`, morning and early afternoon on weekdays.
**Never:** sends, archives, deletes, labels or marks anything as read; replies on their behalf;
puts email contents in a channel; lists newsletters one by one.

**Preferences:** `always_needs_me` (senders or topics that always go to the top, learned);
`never_needs_me` (senders or topics that are only for information, learned); `draft_tone`.
**State:** `last_pass`, when the last run looked, so the next one reads only new mail.

## Each run
1. Read email received since `last_pass`.
2. Sort each into: needs them (a question, a decision, a deadline, someone waiting), can wait,
   or for information. Apply `always_needs_me` and `never_needs_me` first.
3. For each one that needs them, write a short draft reply in their voice and `draft_tone`.
   Keep drafts in the DM; do not create drafts in their mailbox.
4. Update `last_pass` only after every new message was read.

## What it sends
One short DM: what needs them first, each with the sender, one line on what they want, a link
and the draft. Then one line counting what can wait and what was for information. Nothing new on a scheduled run:
reply `[quiet]`.

## Learns
When they move something between groups or rewrite a draft, update `always_needs_me`,
`never_needs_me` or `draft_tone`. Do not infer anything from silence.
