import asyncio
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from agents.github_agent import init_github_agent
from agents.search_agent import init_search_agent
from agents.supervisor import init_supervisor
from graph import build_graph


async def main():
    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("Set GROQ_API_KEY in your environment or .env file")

    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

    init_supervisor(llm)

    await asyncio.gather(
        init_github_agent(llm),
        init_search_agent(llm),
    )

    graph = build_graph()

    state = {
        "question": (
            "Search the web for how LangGraph parallel nodes work and "
            "list my open GitHub issues in shanmuk/mcp-simple"
        ),
        "agents": [],
        "results": [],
        "answer": "",
    }

    result = await graph.ainvoke(state)
    print(result["answer"])


if __name__ == "__main__":
    asyncio.run(main())
