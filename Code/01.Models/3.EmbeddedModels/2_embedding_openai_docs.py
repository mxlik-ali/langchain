from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-ada-002", dimensions=32)
documents = [
    "Mumbai is the capital of Maharashtra",
    "Paris is the capital of France",
    "London is the capital of UK",
    "Delhi is the capital of India",
    "Dhaka is the capital of Bangladesh"
]

result = embedding.embed_documents(documents)

print(str(result))