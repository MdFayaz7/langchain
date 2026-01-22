from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_openai import ChatOpenAI 
llm=ChatOpenAI(model="gpt-4o-mini")
messages=[
    SystemMessage(content="you are a car enthusisast and you are helpful and friendly"),
    HumanMessage(content="buggati"),
]
query=llm.invoke(messages)
print(f"response:{query.content}")


