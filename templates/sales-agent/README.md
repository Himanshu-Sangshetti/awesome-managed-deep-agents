# Sales Agent

Briefs you before calls, drafts the follow-up after, reviews your pipeline and coaches your calls.

A ready-to-deploy [LangSmith Managed Agents](https://docs.langchain.com/langsmith/python/managed-agents-overview) template.

## Built-in skills
- [Account Brief](skills/account-brief/SKILL.md): A one-page brief before a sales or renewal call: what changed, who's in the room, your history, what to aim for.
- [Call Follow-up](skills/call-follow-up/SKILL.md): Follow-up email in your voice, next steps and CRM updates from a call.
- [Pipeline Review](skills/pipeline-review/SKILL.md): Weekly: deals that moved, stalled or slipped, missing fields, forecast risk.
- [Call Coach](skills/call-coach/SKILL.md): Scores a call and gives two or three fixes for next time, each with a line to use.

## Try it in your coding agent

Add these skills to Claude Code, Codex, OpenCode, Gemini CLI or Cursor (needs Node.js 22 or newer):

```bash
npx skills add https://github.com/Himanshu-Sangshetti/awesome-managed-deep-agents/tree/main/templates/sales-agent
```

Then ask, for example: "Prep me for a sales call with Linear tomorrow."

## Run locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), open this folder and run

```bash
uv sync
cp .env.example .env
```

Put your Anthropic API key in the local `.env` file. Leave `TOOLS_MCP_URL` empty to try the agent with pasted data. Run `uv run mda dev` and open the Studio link.

## Try this

> Draft a follow-up to Maria. We owe her the security questionnaire by Friday. She requested a discount that we haven’t approved. Our next call is Tuesday at 3 pm.

## Customize

Edit `instructions.md` for the agent’s role and `skills/` for individual tasks. Each repeatable skill is called a playbook. The shared [scheduling skill](skills/playbooks/SKILL.md) explains how to start or stop a recurring job.

To connect apps, configure a read-only [LangSmith Tool Gateway](https://docs.langchain.com/langsmith/tool-gateway) kit and set `TOOLS_MCP_URL`. For Slack, review the [deployment requirements](https://docs.langchain.com/langsmith/python/managed-agents-quickstart) before running `uv run mda deploy`. Deployment creates hosted resources.
