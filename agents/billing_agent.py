from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

PROJECT_ROOT = Path(__file__).resolve().parent.parent

billing_agent = None


async def init_billing_agent(llm):
    global billing_agent

    client = MultiServerMCPClient(
        {
            "billing": {
                "command": "python",
                "args": [str(PROJECT_ROOT / "mcp_servers" / "billing_server.py")],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()
    billing_agent = create_react_agent(
        llm,
        tools,
        prompt=(
            "You handle billing questions only. "
            "Use get_payment_status for customer payment questions (customer_id). "
            "Use get_invoice for order invoice questions (order_id). "
            "Always call a tool before answering."
        ),
    )
