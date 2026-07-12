from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from state import State

_supervisor_llm = None

SUPERVISOR_PROMPT = """You are a customer support routing supervisor. Given a customer question, decide which specialized agents must handle it.

Available agents:
- orders: order status, shipment tracking, delivery ETA
- billing: invoices, payment status, charges
- account: customer profile, email, plan, shipping address

Return all agents needed. If the question asks for multiple things, include every relevant agent.
Only use these exact agent names: orders, billing, account."""


class AgentRouting(BaseModel):
    agents: list[Literal["orders", "billing", "account"]] = Field(
        description="Agents required to answer the customer question"
    )


def init_supervisor(llm):
    global _supervisor_llm
    _supervisor_llm = llm.with_structured_output(AgentRouting)


async def supervisor(state: State) -> State:
    decision = await _supervisor_llm.ainvoke(
        [
            SystemMessage(content=SUPERVISOR_PROMPT),
            HumanMessage(content=state["question"]),
        ]
    )
    state["agents"] = decision.agents
    return state
