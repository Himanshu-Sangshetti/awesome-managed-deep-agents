"""Slack: DMs always start a run; in a channel, an @mention starts one in that thread.

`mda deploy` creates the Slack app from these settings.
Docs: https://docs.langchain.com/langsmith/python/managed-deep-agents-channels-slack
"""

from managed_deepagents import channels

channel = channels.slack(
    app={"name": "Chief of Staff", "description": "Sorts your inbox, catches the promises you left open and handles event and speaking requests."},
    trigger_mode="thread",
)
