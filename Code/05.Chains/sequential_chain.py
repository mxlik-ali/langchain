from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template='Generate a detailed report about {topic}',
    input_variables=['topic']
)

model = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')

prompt2 = PromptTemplate(
    template='Generate a  5 pointer summary about this \n {report}',
    input_variables=['report']
)

parser = StrOutputParser()

chain = prompt | model | parser | prompt2 | model | parser
result = chain.invoke({'topic':'cricket'})

print(result)