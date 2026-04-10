from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import END, StateGraph
from langchain_core.messages import HumanMessage

from nodes import reason_node
from react_state import AgentState

REASON_NODE = "reason_node"

graph = StateGraph(AgentState)
graph.add_node(REASON_NODE, reason_node)
graph.set_entry_point(REASON_NODE)
graph.add_edge(REASON_NODE, END)

app = graph.compile()

result = app.invoke({
    "messages": [HumanMessage(content="How many days since the last SpaceX launch?")]
})

print(result["messages"][-1].content)