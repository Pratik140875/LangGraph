from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.messages import HumanMessage, AIMessage, AnyMessage
from langgraph.graph import StateGraph, END, add_messages
from typing import Annotated, TypedDict
from langchain_tavily import TavilySearch

load_dotenv()

llm = ChatOpenAI(model="gpt-4o")

class chatbot_state(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]

def chat_node(state: chatbot_state):
    return {
        "messages": [llm.invoke(state["messages"])]
    }

