from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
load_dotenv()

model1 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')
model2 = ChatGoogleGenerativeAI(model = 'gemini-3-flash-preview')


prompt1 = PromptTemplate(
    template='Generate small and simple notes from the following {text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 multiple choice questions from the following {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Megre the notes and quiz into one response and provide me a good formatted response \n Notes:{notes} \n Quiz:{quiz}',
    input_variables=['notes','quiz']
)

parser = StrOutputParser()
notes_chain = prompt1 | model1 | parser
quiz_chain = prompt2 | model2 | parser
parallel_chain = RunnableParallel({
    'notes': notes_chain,
    'quiz': quiz_chain
})

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain
text = """
The definition of an AI agent depends on who you ask. Vendors use it for chatbots and researchers for autonomous systems, while engineering teams often use the term as an umbrella label for automated systems they’ve deployed. Four years into shipping production agents, our definition is:

An AI agent is a system that uses a large language model to decide the control flow of an application.
How agentic the system is depends on how much control flow the model owns. At one end is a simple LLM router, and at the other is a system that picks its own tools and runs over long horizons. The more control you give the model, the more robust your tooling needs to be, especially for observability, evals, memory, permissions, and safe execution.

This definition gives us a practical way to distinguish agents from workflows, describe levels of autonomy, and decide what production infrastructure a system needs.

What is an AI agent?
The common perception is that an AI agent is a system that pursues a goal by iteratively taking actions, evaluating progress, and deciding its own next steps. Anthropic offers a complementary operational definition: agents are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks.

Those definitions describe behavior, but for teams building production systems, the distinction is simpler. An agent starts when the model chooses the next step, rather than only producing text as code carries out a predefined sequence.

Autonomy is a spectrum
Most production systems sit between a workflow and a fully autonomous agent. Their position on that spectrum depends on how much control the model has over outputs, next steps, and available tools.

The spectrum framing lets us stop arguing about which system is "really" an agent and focus on the engineering requirements at different levels of autonomy. Autonomous vehicles got there first. Nobody asks whether a Level 2 driver-assist system is "really" self-driving, because the industry agreed on a numbered scale and engineers talk about which level they are shipping. The AI industry hasn't agreed on its own grading system yet.

The chart below maps six levels of autonomy. For each level, it shows who controls three important decisions.

Who decides the output of each step?
Who decides which step comes next?
Who decides what steps are available?
"""
result = chain.invoke({'text':text})
print(result)