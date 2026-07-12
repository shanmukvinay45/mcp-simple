from typing import TypedDict


class State(TypedDict):
    question: str
    agents: list
    results: list
    answer: str
