"""Apps (CRM, email, calendar) through a LangSmith Tool Gateway kit, searched not preloaded.

Set TOOLS_MCP_URL to your kit's MCP URL. Without it the agent works from what people paste.
Docs: https://docs.langchain.com/langsmith/tool-gateway
"""

import os

from managed_deepagents import define_mcp

TOOLS_MCP_URL = os.environ.get("TOOLS_MCP_URL", "")

servers = {}
if TOOLS_MCP_URL:
    servers["tools"] = {
        "transport": "http",
        "url": f"{TOOLS_MCP_URL.split('?')[0]}?mode=search",
        "auth": "langsmith",
    }

mcp = define_mcp(servers=servers)
