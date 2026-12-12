"""Slack: DMs always start a run; in a channel, an @mention starts one in that thread.

`mda deploy` creates the Slack app from these settings.
Docs: https://docs.langchain.com/langsmith/python/managed-deep-agents-channels-slack
"""

from managed_deepagents import channels

channel = channels.slack(
    app={"name": "Agent Ops", "description": "Watches your agents' LangSmith traces and tells you about new failures, cost spikes and score drops."},
    trigger_mode="thread",
)
