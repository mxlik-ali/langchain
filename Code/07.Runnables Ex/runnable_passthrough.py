from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
load_dotenv()

model1 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')

prompt = PromptTemplate(
    template='Write a joke about this {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Write the explanation of this {joke}',
    input_variables=['joke']
)
parser = StrOutputParser()

chain = RunnableSequence(prompt,model1, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explaination': RunnableSequence(prompt2, model1, parser)
})

final_chain = chain | parallel_chain
result = final_chain.invoke({'topic':'AI'})
print(result)