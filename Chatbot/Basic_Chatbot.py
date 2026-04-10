from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END, add_messages
from langchain_core.messages import HumanMessage, AnyMessage

from typing import Annotated, TypedDict

load_dotenv()

llm = ChatOpenAI(model="gpt-4o")

class chatbot_state(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

def chat_node(state: chatbot_state):
    return {
        "messages": [llm.invoke(state["messages"])]
    }

graph = StateGraph(chatbot_state)
graph.add_node("chat", chat_node)
graph.set_entry_point("chat")
graph.add_edge("chat", END)

app = graph.compile()

while True:
    user_input = input("User: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting chatbot.")
        break
    
    response = app.invoke({"messages": [HumanMessage(content=user_input)]})
    print(f"Chatbot: {response['messages'][-1].content}")
