from typing import List, TypedDict
from langgraph.graph import END, StateGraph

class ComplexState(TypedDict):
    count: int
    history: List[int]
    sum: int

def update_state(state: ComplexState) -> ComplexState:
    new_count = state["count"] + 1
    return {
        "count": new_count,
        "history": state["history"] + [new_count],
        "sum": state["sum"] + new_count
    }

def should_continue(state: ComplexState):
    if state["count"] < 10:
        return "update"
    return END

graph = StateGraph(ComplexState)
graph.add_node("update", update_state)
graph.add_conditional_edges("update", should_continue)
graph.set_entry_point("update")

app = graph.compile()
response = app.invoke({"count": 0, "history": [], "sum": 0})
print(response)