from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
import datetime

llm = ChatOpenAI(model="gpt-4o")

@tool
def get_system_time(format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Returns the current date and time in the specified format."""
    return datetime.datetime.now().strftime(format)

search_tool = TavilySearch(max_results=3)

tools = [get_system_time, search_tool]

react_agent_runnable = create_react_agent(model=llm, tools=tools)