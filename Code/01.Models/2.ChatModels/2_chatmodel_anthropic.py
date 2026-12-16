from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()
model = ChatAnthropic(model = 'claude-opus-5-5	', temperature=0, max_completion_tokens=20)
result = model.invoke("What is the capital of India?")
print(result)