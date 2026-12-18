from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableBranch
load_dotenv()

model1 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')

prompt = PromptTemplate(
    template='Write a detailed report about this {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Write the summary of this {report}, start the reponse saying this is summarized version ',
    input_variables=['report']
)
parser = StrOutputParser()

chain = RunnableSequence(prompt,model1, parser)
summarize_chain = RunnableSequence(prompt2, model1, parser)

parallel_chain = RunnableBranch(
    (lambda x : len(x.split()) > 300, summarize_chain),
    RunnablePassthrough(),
)

final_chain = chain | parallel_chain
result = final_chain.invoke({'topic':'AI'})
print(result)