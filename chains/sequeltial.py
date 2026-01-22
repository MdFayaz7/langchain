from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
load_dotenv()
prompt1=PromptTemplate("write a caption to {name} about {topic}")
prompt2=PromptTemplate("give me the rating for this caption {caption}")
model=ChatOpenAI()
parser=StrOutputParser()
chain=prompt1|model|parser|prompt2|model|parser
result=chain.invoke({"name":"fayaz","topic":"doremon"})
print(result)