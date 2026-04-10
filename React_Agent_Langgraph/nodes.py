from agent_reason_runnable import react_agent_runnable
from react_state import AgentState

def reason_node(state: AgentState):
    result = react_agent_runnable.invoke({"messages": state["messages"]})
    return {"messages": result["messages"]}

# act_node is no longer needed — create_react_agent handles tool execution internally