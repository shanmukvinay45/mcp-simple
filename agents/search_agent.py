import os

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

search_agent = None


async def init_search_agent(llm):
    global search_agent

    api_key = os.getenv("BRAVE_API_KEY")
    if not api_key:
        raise ValueError("Set BRAVE_API_KEY in your environment or .env file")

    client = MultiServerMCPClient(
        {
            "brave": {
                "command": "npx",
                "args": ["-y", "@brave/brave-search-mcp-server"],
                "transport": "stdio",
                "env": {"BRAVE_API_KEY": api_key},
            }
        }
    )

    tools = await client.get_tools()
    search_agent = create_react_agent(
        llm,
        tools,
        prompt=(
            "You are a web research assistant. Use Brave Search tools to find documentation, "
            "tutorials, and answers on the internet. Always call a tool before answering."
        ),
    )
