---
name: playbooks
description: "How to run, schedule, change or stop a playbook (a skill whose description starts with \"Playbook:\"), with each person's own settings. Use when someone wants a job done on repeat, asks what you can do, or wants to change or stop a schedule."
metadata:
  internal: true
---

# Playbooks

A playbook is a skill for one repeatable job; its description starts with "Playbook:".
Running one once needs nothing but the skill. Putting one on a schedule gives the person
a schedule and a small settings file. The skill stays shared.

## Settings file
`/memories/user/playbooks/<name>.md` holds only what is personal:

```yaml
---
playbook: pipeline-review
preferences:
  stall_days: 21
  format: Five bullets max
state:
  last_snapshot: {}
---
```

`preferences` are the person's inputs and differences from the skill's defaults. `state`
is working data between runs. Never copy the skill's steps or rules here. Preferences
change defaults, never the skill's **Never** list.

## Schedule
On their yes:
1. Check the playbook's **Needs**. If a required app is missing, say which one and how
   to connect it, and offer to run it on pasted data instead.
2. Write the settings file with what you already know.
3. Call `schedule_playbook` with the skill's default schedule unless they gave one, and
   their timezone. Ask the timezone only if you don't know it.
4. Tell them when it runs. Run it once now if that's useful.

Check `list_playbook_schedules` first so the same playbook is never scheduled twice.

## Change, stop, run
- **Change:** edit the settings file. For new timing, cancel and schedule again.
- **Stop:** `cancel_playbook_schedule`. Keep the settings file in case they resume.
- **Run:** read the playbook skill and the settings file, do the work, then update
  `state` and any preference they corrected. Save quietly: don't mention saving
  state or settings in the reply unless they asked.

## Offering
When someone asks what you can do, list your playbooks in one line each. Offer a
schedule when they ask for the same job twice or name a cadence. Never during a
scheduled run, and never again after a no.
