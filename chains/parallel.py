
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from langchain.schema.runnable import RunnableParallel
load_dotenv()
prompt1=PromptTemplate(template='generate me short notes of 10 lines for {text}')
prompt2=PromptTemplate(template='generate me  bullet points {text}')
prompt3=PromptTemplate(template='merege both of them {notes} and {bullets}')
model=ChatOpenAI()
parser=StrOutputParser()
parallel=RunnableParallel({
    'notes':prompt1|model|parser,
    'bulltes':prompt2|model|parser
})
mergechain=prompt3|model|parser
chain=parallel|mergechain
text = """
Support vector machines (SVMs) are a set of supervised learning methods used for classification, regression and outliers detection.
"""
result=chain.invoke({'text':text})
print(result)
chain.get_graph().print_ascii()
