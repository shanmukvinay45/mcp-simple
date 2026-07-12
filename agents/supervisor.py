from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from state import State

_supervisor_llm = None

SUPERVISOR_PROMPT = """You are a developer research routing supervisor. Given a question, decide which specialized agents must handle it.

Available agents:
- github: repositories, issues, pull requests, code search, commits, GitHub files
- search: web search for docs, tutorials, errors, how-to guides, latest information

Return all agents needed. If the question asks for multiple things, include every relevant agent.
Only use these exact agent names: github, search."""


class AgentRouting(BaseModel):
    agents: list[Literal["github", "search"]] = Field(
        description="Agents required to answer the developer question"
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
