from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda
load_dotenv()

model1 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')

prompt = PromptTemplate(
    template='Write a joke about this {topic}',
    input_variables=['topic']
)

def word_count(text):
    return len(text.split())

word_count_run = RunnableLambda(word_count)
parser = StrOutputParser()

chain = RunnableSequence(prompt,model1, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': word_count_run
})

final_chain = chain | parallel_chain
result = final_chain.invoke({'topic':'AI'})
print(result)