from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
load_dotenv()

model1 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')

prompt1 = PromptTemplate(
    template='Generate a tweet about this {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a linkedin post about this {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

tweet_chain = RunnableSequence(prompt1, model1, parser)
linkedin_chain = RunnableSequence(prompt2, model1, parser)

parallel_chain = RunnableParallel({
    'tweet': tweet_chain,
    'linkedin': linkedin_chain
})

result = parallel_chain.invoke({'topic':'AI'})
print(result)