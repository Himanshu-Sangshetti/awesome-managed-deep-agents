"""Slack: DMs always start a run; in a channel, an @mention starts one in that thread.

`mda deploy` creates the Slack app from these settings.
Docs: https://docs.langchain.com/langsmith/python/managed-deep-agents-channels-slack
"""

from managed_deepagents import channels

channel = channels.slack(
    app={"name": "Sales Agent", "description": "Briefs you before calls, drafts the follow-up after, reviews your pipeline and coaches your calls."},
    trigger_mode="thread",
)
