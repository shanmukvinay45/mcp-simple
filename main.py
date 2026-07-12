import asyncio
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from agents.account_agent import init_account_agent
from agents.billing_agent import init_billing_agent
from agents.orders_agent import init_orders_agent
from agents.supervisor import init_supervisor
from graph import build_graph


async def main():
    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("Set GROQ_API_KEY in your environment or .env file")

    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

    init_supervisor(llm)

    await asyncio.gather(
        init_orders_agent(llm),
        init_billing_agent(llm),
        init_account_agent(llm),
    )

    graph = build_graph()

    state = {
        "question": "Where is order 8821 and what is the payment status for customer 42?",
        "agents": [],
        "results": [],
        "answer": "",
    }

    result = await graph.ainvoke(state)
    print(result["answer"])


if __name__ == "__main__":
    asyncio.run(main())
