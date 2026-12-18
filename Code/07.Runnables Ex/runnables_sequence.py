from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
load_dotenv()

model1 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')

prompt = PromptTemplate(
    template='Write a joke about this {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

chain = RunnableSequence(prompt,model1, parser)
result = chain.invoke({'topic':'AI'})
print(result)