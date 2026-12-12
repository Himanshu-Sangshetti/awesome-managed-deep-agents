# Chief of Staff

A LangSmith Managed Agent. `agent.py` defines it, `instructions.md` is its prompt, each job is
a playbook in `skills/`, and keys go in `.env`.
Docs: https://docs.langchain.com/langsmith/python/managed-agents-quickstart

- `uv sync`, then `mda dev` runs it locally with LangSmith Studio.
- Don't run `mda deploy` unless the person asks: it changes hosted infrastructure.
- Don't change `name` in `agent.py` after deploying; it is the agent's identity.
- A new job is a new `skills/<name>/SKILL.md` in the shape of the others.
