from dotenv import load_dotenv
load_dotenv()

from search import make_chunks

long_doc = {"id": "demo", "title": "Demo", "text": "Refunds take 3 days. " * 40}
chunks = make_chunks([long_doc], size=300, overlap=50)
print(len(long_doc["text"]), "characters became", len(chunks), "chunks")
print(chunks[0].id, chunks[0].metadata)