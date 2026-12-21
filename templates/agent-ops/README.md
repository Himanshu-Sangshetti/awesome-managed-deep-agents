# Agent Ops

Watches your agents' LangSmith traces and tells you about new failures, cost spikes and score drops.

A ready-to-deploy [LangSmith Managed Agents](https://docs.langchain.com/langsmith/python/managed-agents-overview) template.

## Built-in skills
- [Agent Health](skills/agent-health/SKILL.md): New failures, cost spikes and score drops in your agents' LangSmith traces.

## Try it in your coding agent

Add these skills to Claude Code, Codex, OpenCode, Gemini CLI or Cursor (needs Node.js 22 or newer):

```bash
npx skills add https://github.com/Himanshu-Sangshetti/awesome-managed-deep-agents/tree/main/templates/agent-ops
```

Then ask, for example: "Check my agents' LangSmith traces for new failures this week."

## Run locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), open this folder and run

```bash
uv sync
cp .env.example .env
```

Put your Anthropic API key in the local `.env` file. Leave `TOOLS_MCP_URL` empty to try the agent with pasted data. Run `uv run mda dev` and open the Studio link.

## Try this

> Summarize what changed in research-agent. Yesterday we saw 310 runs, 18 timeouts, median cost $0.30 and median latency 11 seconds. Last week’s daily averages were 305 runs, 4 timeouts, $0.30 and 11.3 seconds. Don’t invent trace links.

## Customize

Edit `instructions.md` for the agent’s role and `skills/` for individual tasks. Each repeatable skill is called a playbook. The shared [scheduling skill](skills/playbooks/SKILL.md) explains how to start or stop a recurring job.

To connect apps, configure a read-only [LangSmith Tool Gateway](https://docs.langchain.com/langsmith/tool-gateway) kit and set `TOOLS_MCP_URL`. For Slack, review the [deployment requirements](https://docs.langchain.com/langsmith/python/managed-agents-quickstart) before running `uv run mda deploy`. Deployment creates hosted resources.
