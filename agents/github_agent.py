import os

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

github_agent = None


async def init_github_agent(llm):
    global github_agent

    token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not token:
        raise ValueError("Set GITHUB_PERSONAL_ACCESS_TOKEN in your environment or .env file")

    client = MultiServerMCPClient(
        {
            "github": {
                "url": "https://api.githubcopilot.com/mcp/",
                "transport": "streamable_http",
                "headers": {"Authorization": f"Bearer {token}"},
            }
        }
    )

    tools = await client.get_tools()
    github_agent = create_react_agent(
        llm,
        tools,
        prompt=(
            "You are a GitHub assistant. Use GitHub tools to answer questions about "
            "repositories, issues, pull requests, and code. Always call a tool before answering."
        ),
    )
