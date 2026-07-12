import asyncio

from langgraph.graph import END, START, StateGraph

import agents.github_agent as github_agent_module
import agents.search_agent as search_agent_module
from agents.supervisor import supervisor
from state import State


async def github_node(state: State) -> str:
    result = await github_agent_module.github_agent.ainvoke(
        {"messages": [("user", state["question"])]}
    )
    return result["messages"][-1].content


async def search_node(state: State) -> str:
    result = await search_agent_module.search_agent.ainvoke(
        {"messages": [("user", state["question"])]}
    )
    return result["messages"][-1].content


async def execute(state: State) -> State:
    tasks = []

    if "github" in state["agents"]:
        tasks.append(github_node(state))
    if "search" in state["agents"]:
        tasks.append(search_node(state))

    state["results"] = await asyncio.gather(*tasks) if tasks else []
    return state


async def merge(state: State) -> State:
    state["answer"] = "\n\n".join(state["results"])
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
