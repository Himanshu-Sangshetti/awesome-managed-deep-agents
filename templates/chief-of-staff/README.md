# Chief of Staff

Sorts your inbox, catches the promises you left open and handles event and speaking requests.

A ready-to-deploy [LangSmith Managed Agents](https://docs.langchain.com/langsmith/python/managed-agents-overview) template.

## Built-in skills
- [Inbox Triage](skills/inbox-triage/SKILL.md): Sorts email into needs you, can wait and for information, with draft replies.
- [Open Loops](skills/open-loops/SKILL.md): Promises and replies you left open across email, Slack and meetings, with drafts to close them.
- [Event Requests](skills/event-requests/SKILL.md): Scores event, sponsorship and speaking asks against your goals and budget, and drafts a reply.

## Try it in your coding agent

Add these skills to Claude Code, Codex, OpenCode, Gemini CLI or Cursor (needs Node.js 22 or newer):

```bash
npx skills add https://github.com/Himanshu-Sangshetti/awesome-managed-deep-agents/tree/main/templates/chief-of-staff
```

Then ask, for example: "What did I promise people this week and not do yet?"

## Run locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), open this folder and run

```bash
uv sync
cp .env.example .env
```

Put your Anthropic API key in the local `.env` file. Leave `TOOLS_MCP_URL` empty to try the agent with pasted data. Run `uv run mda dev` and open the Studio link.

## Try this

> What do I still owe people? On Monday I promised Priya the pricing sheet. On Tuesday Raj asked for a review of PR #412 before release. On Wednesday I sent Priya the sheet.

## Customize

Edit `instructions.md` for the agent’s role and `skills/` for individual tasks. Each repeatable skill is called a playbook. The shared [scheduling skill](skills/playbooks/SKILL.md) explains how to start or stop a recurring job.

To connect apps, configure a read-only [LangSmith Tool Gateway](https://docs.langchain.com/langsmith/tool-gateway) kit and set `TOOLS_MCP_URL`. For Slack, review the [deployment requirements](https://docs.langchain.com/langsmith/python/managed-agents-quickstart) before running `uv run mda deploy`. Deployment creates hosted resources.
