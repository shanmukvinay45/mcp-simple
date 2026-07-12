from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

PROJECT_ROOT = Path(__file__).resolve().parent.parent

account_agent = None


async def init_account_agent(llm):
    global account_agent

    client = MultiServerMCPClient(
        {
            "account": {
                "command": "python",
                "args": [str(PROJECT_ROOT / "mcp_servers" / "account_server.py")],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()
    account_agent = create_react_agent(
        llm,
        tools,
        prompt="You handle customer profile and address questions only. Always call a tool before answering.",
    )
