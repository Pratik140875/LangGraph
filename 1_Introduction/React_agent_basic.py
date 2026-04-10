from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_tavily import TavilySearch
import datetime
import os

load_dotenv() 

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.9)

search = TavilySearch(search_depth="basic")

@tool
def get_system_time(format: str = "%Y-%m-%d %H:%M:%S"):
    """ Returns the current date and time in the specified format """

    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime(format)
    return formatted_time

tools = [search, get_system_time]
agent = create_agent(llm, tools)

for step in agent.stream(
    {"messages": [{"role": "user", "content": "How many days since Indian Cricket team won the World Cup?"}]},
    stream_mode="updates"  # shows each node's output as it happens
):
    for node, output in step.items():
        print(f"\n--- Step: {node} ---")
        for message in output.get("messages", []):
            message.pretty_print()  # nicely formatted output       