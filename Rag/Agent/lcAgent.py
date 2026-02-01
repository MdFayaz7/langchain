
from langchain_core.prompts import prompt
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchRun

search_tool=DuckDuckGoSearchRun()

@tool
def getweather(loc:str)-> str:
    """ This fuction fetches weather from the api"""
    url=f'https://api.weatherstack.com/current?access_key=4d1d8ae207a8c845a52df8a67bf3623e&query={city}'
    response=requests.get(url)
    return response.json()


 llm=ChatOpenAI()


 from langchain.agents import create_react_agent, AgentExecutor
 from langchain import hub

 prompt=hub.pull("hwchase17/react")

 agent=create_react_agent(
    llm=llm,
    prompt=prompt,
    tools=[search_tool,getweather]
 )

 agent_executor=AgentExecutor(
    agent=agent,
    tools=[search_tool,getweather],
    verbose=True
 )

 response=agent_executor.invoke({"input":"find the capital of Madhya Pradesh, then find it's current weather condition"})
 print(response)