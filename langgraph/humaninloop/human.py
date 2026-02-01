from email import message
from typing import TypedDict,Annotated
from langchain_core.messages import HumanMessage
from langchain_core.messages.system import SystemMessage
from langchain_core.messages.tool import tool_call
from langgraph.graph import add_messages,StateGraph,END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
from langchain_community.tools import SerpAPIWraper
from langgraph.prebuilt import ToolNode

from pydantic import config

load_dotenv()
SERPAPI_API_KEY="your_key_here"
serp=SerpAPIWraper()
tools=[serp]

sqliteconnec=sqlite3.connect("checkpointer.sqlite",check_same_thread=False)
memory=SqliteSaver()
llm=ChatOpenAI()
llm_with_tool=llm.bind_tools(tools)
class basicChatstate(TypedDict) :
    message:Annotated[list,add_messages]
def chatbot(state:basicChatstate) :
    return {
        "message":llm_with_tool.invoke(state["message"])
    }

def should_use_tool(state:basicChatstate):
    last_message = state["messages"][-1]

    # If the LLM asked for a tool, route to tool node
    if last_message.tool_calls:
        return "tools"

    # Otherwise, finish
    return END


graph=StateGraph(basicChatstate)
graph.add_node("chatbot",chatbot)
tool_node=ToolNode(tools)
graph.add_node("tool_node",tool_node)
graph.add_conditional_edges("chatbot",should_use_tool)
graph.add_edge("tool_node","chatbot")
graph.set_entry_point("chatbot")
app=graph.compile(checkpointer=memory,interrupt_before=tools)
config={
    "configarable":{"thread_id":1}
}
first_turn=True
while True:
    userin=input("user:")
    if (userin in["exit","end"]):
        break
    if first_turn :
        input_messages=[SystemMessage(content="Use web search for current or factual questions."),HumanMessage(content=userin)]
        first_turn=False
    else:
        input_messages=[HumanMessage(content=userin)]
    events=app.stream({"message":input_messages},config=config,stream_mode="values")    

    for event in events:
        last_message=event[message][-1]
        if last_message.tool_calls :
          print("tool request")
          for call in last_message.tool_calls :
            print(call)

            approve=input("y/n")
            if approve.lower=='y':
               events=app.stream(None,config=config,stream_mode="values")

            else:
              print("call denied")

        if last_message.content: 
          print("AI:"+last_message.content)

