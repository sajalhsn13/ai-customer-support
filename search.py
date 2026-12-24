# file: search.py
import re
from functools import lru_cache

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pydantic import BaseModel, Field
from rank_bm25 import BM25Okapi

from data import DOCS
from llm import embeddings, llm


def tokenize(text):
    # \w misses Bangla vowel signs, so the Bangla block is added by hand.
    # The hyphen keeps codes such as JG-E42 in one piece.
    return re.findall(r"[\w\u0980-\u09FF]+(?:-[\w\u0980-\u09FF]+)*", text.lower())


def make_chunks(docs, size=300, overlap=50):
    splitter = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap)
    chunks = []
    for d in docs:
        for i, part in enumerate(splitter.split_text(d["text"])):
            chunks.append(Document(
                id=f"{d['id']}-{i}",
                page_content=f"{d['title']}: {part}",   # title gives the chunk context
                metadata={"doc_id": d["id"], "title": d["title"]}))
    return chunks


CHUNKS = {c.id: c for c in make_chunks(DOCS)}
_ids = list(CHUNKS)
_bm25 = BM25Okapi([tokenize(CHUNKS[i].page_content) for i in _ids])


def keyword_search(query, k=5):
    scores = _bm25.get_scores(tokenize(query))
    ranked = sorted(zip(_ids, scores), key=lambda p: p[1], reverse=True)
    return [i for i, s in ranked[:k] if s > 0]


@lru_cache(maxsize=1)
def vector_store():
    store = InMemoryVectorStore(embeddings)
    store.add_documents(list(CHUNKS.values()), ids=_ids)
    return store


def vector_search(query, k=5):
    return [d.id for d in vector_store().similarity_search(query, k=k)]


def rrf(rankings, c=60):
    """Reciprocal Rank Fusion: uses positions only, never raw scores."""
    scores = {}
    for ranking in rankings:
        for pos, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (c + pos)
    return sorted(scores, key=scores.get, reverse=True)


def hybrid_search(query, k=5):
    return rrf([keyword_search(query, 10), vector_search(query, 10)])[:k]


class Ranking(BaseModel):
    ranked_ids: list[str] = Field(description="Passage ids, most useful first")


def rerank(query, ids, top_n=3):
    passages = "\n".join(f"[{i}] {CHUNKS[i].page_content}" for i in ids)
    result = llm.with_structured_output(Ranking).invoke(
        "Order the passages by how well they answer the question.\n"
        f"Question: {query}\nPassages:\n{passages}")
    good = [i for i in dict.fromkeys(result.ranked_ids) if i in ids]   # drop invented ids
    return (good + [i for i in ids if i not in good])[:top_n]


def retrieve(query, top_n=3):
    return rerank(query, hybrid_search(query, k=6), top_n)