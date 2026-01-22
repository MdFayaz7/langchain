from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
llm=ChatOpenAI(model="gpt-4o-mini")
template="write a caption to {name} about {topic}"
prompt=PromptTemplate.from_template(template)
prompttemplate=prompt.invoke({"name":"fayaz","topic":"love"})
result=llm.invoke(prompttemplate)
print(result.content)

