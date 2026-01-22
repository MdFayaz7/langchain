
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableBranch
from langchain_openai import ChatOpenAI


parser=StrOutputParser()
model=ChatOpenAI()
prompt1=PromptTemplate(
    template="tell me the feedback is good or bad only"

)
prompt2=PromptTemplate(
    template="give me the feedback is good"

)
prompt3=PromptTemplate(
    template="tell me the feedback is bad"

)
classifi_chain=prompt1|model|parser
branch_chain=RunnableBranch(
    (lambda x:x.sentiment=='good',prompt2|model|parser),
    (lambda x:x.sentiment=='bad',prompt3|model|parser)

)
chain=classifi_chain|branch_chain
r=chain.invoke({'feedback':'this is beatiful car'})
print(r)
chain.get_graph.print_ascii()