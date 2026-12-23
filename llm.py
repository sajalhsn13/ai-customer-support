# file: llm.py
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

CHAT_MODEL = "gpt-6-luna"
EMBED_MODEL = "text-embedding-3-small"

llm = ChatOpenAI(model=CHAT_MODEL, reasoning_effort="low", timeout=30, max_retries=2)
embeddings = OpenAIEmbeddings(model=EMBED_MODEL)