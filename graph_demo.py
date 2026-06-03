from typing import TypedDict
from langgraph.graph import StateGraph


class State(TypedDict):
    message: str


def topic_agent(state):
    return {
        "message":
            state["message"] +
            " -> TopicAgent"
    }


def platform_agent(state):
    return {
        "message":
            state["message"] +
            " -> PlatformAgent"
    }


builder = StateGraph(State)

builder.add_node(
    "topic",
    topic_agent
)

builder.add_node(
    "platform",
    platform_agent
)

builder.set_entry_point("topic")

builder.add_edge(
    "topic",
    "platform"
)

graph = builder.compile()

result = graph.invoke(
    {
        "message":
            "中国高铁"
    }
)

print(result)