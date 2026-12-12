"""The Chief of Staff agent: model, instructions, playbook skills and schedule tools.

MDA finds instructions.md, skills/, memory.py, identity.py, tools/mcp.py, sandbox/ and
channels/ by name. Docs: https://docs.langchain.com/langsmith/python/managed-deep-agents-agent-definition
"""

import os

from managed_deepagents import define_deep_agent

from tools.schedules import SCHEDULE_TOOLS

agent = define_deep_agent(
    name="chief-of-staff",
    model=os.environ.get("AGENT_MODEL", "anthropic:claude-sonnet-5-5"),
    tools=SCHEDULE_TOOLS,
)
