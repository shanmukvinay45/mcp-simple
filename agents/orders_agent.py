from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

PROJECT_ROOT = Path(__file__).resolve().parent.parent

orders_agent = None


async def init_orders_agent(llm):
    global orders_agent

    client = MultiServerMCPClient(
        {
            "orders": {
                "command": "python",
                "args": [str(PROJECT_ROOT / "mcp_servers" / "orders_server.py")],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()
    orders_agent = create_react_agent(
        llm,
        tools,
        prompt="You handle order and shipment questions only. Always call a tool before answering.",
    )
