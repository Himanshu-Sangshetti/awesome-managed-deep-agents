# Contributing

Start with a task that someone can try using pasted data. Include a short, fictional example in the template README.

## Add a skill

1. Copy a related directory under `templates/<agent>/skills/`. Use a lowercase, hyphenated directory name that matches the skill’s `name`.
2. Describe when to use it. Follow the existing `SKILL.md` structure for inputs, boundaries, schedule, preferences, state, steps, output, and learning.
3. Reference the skill under **Your job** in `instructions.md` and link it from the agent README. Make scheduled runs opt-in and keep external changes under the user’s control.

## Add an agent

Copy a template, update the agent name, project metadata, Slack definition, instructions, and skills. Update the root README. Keep each agent usable in isolation. Changes to shared memory, identity, scheduling, or tool configuration should work across all templates.

## Check the change

From the repository root, run the structural checks and build the agent you changed.

```bash
python3 scripts/check.py
cd templates/sales-agent
uv sync
uv run mda build
```

Try the example with `uv run mda dev`. Include the input and expected behavior in your pull request. Use fictional data and keep personal messages, credentials, and generated builds out of commits.
