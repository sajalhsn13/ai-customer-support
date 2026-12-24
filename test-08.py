from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class Ticket(TypedDict, total=False):
    text: str
    route: str
    reply: str


def triage(state):
    return {"route": "person" if "complaint" in state["text"].lower() else "bot"}


graph = StateGraph(Ticket)
graph.add_node("triage", triage)
graph.add_node("bot", lambda s: {"reply": "Bot will answer"})
graph.add_node("person", lambda s: {"reply": "Sent to a person"})
graph.add_edge(START, "triage")
graph.add_conditional_edges("triage", lambda s: s["route"], ["bot", "person"])
graph.add_edge("bot", END)
graph.add_edge("person", END)
flow = graph.compile()
print(flow.invoke({"text": "I have a complaint"})["reply"])   # Sent to a person