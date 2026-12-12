"""Each person's memory at /memories/user/: their preferences and playbook settings.

User memory loads in that person's Slack DMs and in API runs made with their own token.
Docs: https://docs.langchain.com/langsmith/python/managed-deep-agents-memory
"""

from managed_deepagents import MemoryLayer, define_memory

memory = define_memory(user=MemoryLayer())
