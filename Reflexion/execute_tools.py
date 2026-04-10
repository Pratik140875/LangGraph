import json
from typing import List, Dict, Any
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage, BaseMessage
from langchain_community.tools import TavilySearchResults

#Create the tavily search tool
tavily_search = TavilySearchResults(max_results=3)

#Function to execute search queries from AnswerQuestion tool calls
def execute_tool(state: List[BaseMessage]) -> List[BaseMessage]:
    last_AI_Message: AIMessage = state[-1]  # Assuming the last message is always an AIMessage

    # Extract tool calls from the AI message
    if not hasattr(last_AI_Message, "tool_calls") or not last_AI_Message.tool_calls:
        return []  # No tool calls to execute
    
    # Process the AnswerQuestion or ReviseAnswer tool calls to extract search queries
    tool_messages = []

    for tool_call in last_AI_Message.tool_calls:
        if tool_call["name"] in ["AnswerQuestion", "ReviseAnswer"]:
            call_id = tool_call["id"]
            search_queries = tool_call["args"].get("search_queries", [])

            #execute each search query using  the tavily tool

            query_results = {}
            for query in search_queries:
                results = tavily_search.invoke(query)
                query_results[query] = results

            # Create a ToolMessage with the search results
            tool_messages.append(
                ToolMessage(
                content=json.dumps(query_results),
                tool_call_id = call_id
                )
            )

    return tool_messages

# Example usage
test_state = [
    HumanMessage(
        content="Write about how small business can leverage AI to grow"
    ),
    AIMessage(
        content="", 
        tool_calls=[
            {
                "name": "AnswerQuestion",
                "args": {
                    'answer': '', 
                    'search_queries': [
                            'AI tools for small business', 
                            'AI in small business marketing', 
                            'AI automation for small business'
                    ], 
                    'reflection': {
                        'missing': '', 
                        'superfluous': ''
                    }
                },
                "id": "call_KpYHichFFEmLitHFvFhKy1Ra",
            }
        ],
    )
]

# Execute the tools
# results = execute_tools(test_state)

# print("Raw results:", results)
# if results:
#     parsed_content = json.loads(results[0].content)
#     print("Parsed content:", parsed_content)