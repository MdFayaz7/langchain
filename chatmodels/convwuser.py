from dotenv import load_dotenv
load_dotenv()
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_openai import ChatOpenAI 
llm=ChatOpenAI(model="gpt-4o-mini")
chathistory=[]
system_message=SystemMessage(content="you are helpful and friendly AI assistant")
chathistory.append(system_message)
while True:
    query=input("user:")
    if query.lower()=="exit":
        break
    chathistory.append(HumanMessage(content=query))
    result=llm.invoke(chathistory)
    response=result.content
    chathistory.append(AIMessage(content=response))
    print(f"AI:{response}")
print("chathistory")
print(chathistory)    
