import asyncio

from langgraph.graph import END, START, StateGraph

import agents.account_agent as account_agent_module
import agents.billing_agent as billing_agent_module
import agents.orders_agent as orders_agent_module
from agents.supervisor import supervisor
from state import State


async def orders_node(state: State) -> str:
    result = await orders_agent_module.orders_agent.ainvoke(
        {"messages": [("user", state["question"])]}
    )
    return result["messages"][-1].content


async def billing_node(state: State) -> str:
    result = await billing_agent_module.billing_agent.ainvoke(
        {"messages": [("user", state["question"])]}
    )
    return result["messages"][-1].content


async def account_node(state: State) -> str:
    result = await account_agent_module.account_agent.ainvoke(
        {"messages": [("user", state["question"])]}
    )
    return result["messages"][-1].content


async def execute(state: State) -> State:
    tasks = []

    if "orders" in state["agents"]:
        tasks.append(orders_node(state))
    if "billing" in state["agents"]:
        tasks.append(billing_node(state))
    if "account" in state["agents"]:
        tasks.append(account_node(state))

    state["results"] = await asyncio.gather(*tasks) if tasks else []
    return state


async def merge(state: State) -> State:
    state["answer"] = "\n".join(state["results"])
    return state


def build_graph():
    builder = StateGraph(State)

    builder.add_node("supervisor", supervisor)
    builder.add_node("execute", execute)
    builder.add_node("merge", merge)

    builder.add_edge(START, "supervisor")
    builder.add_edge("supervisor", "execute")
    builder.add_edge("execute", "merge")
    builder.add_edge("merge", END)

    return builder.compile()
