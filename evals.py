# file: evals.py
import math

from pydantic import BaseModel, Field

from llm import llm
from rag import answer_question
from search import CHUNKS, hybrid_search, keyword_search, retrieve, vector_search

GOLDEN = [   # question, relevant doc id (None = must refuse), a fact the answer must contain
    ("My earbuds show JG-E42, what should I do?", "error-e42", "10 seconds"),
    ("PowerCell shows JG-E24", "error-e24", "30 minutes"),
    ("When will I get my money back on my card?", "refunds", "7 to 10"),
    ("Can I send back opened headphones?", "returns", "hygiene"),
    ("How much is delivery to Sylhet?", "shipping", "120"),
    ("How long is the BassPod X2 warranty?", "warranty", "6 month"),
    ("Can I pay cash for a 7000 taka order?", "cod", "5000"),
    ("Someone from the shop asked for my OTP", "security", "never"),
    ("Do you sell laptops on installment?", None, None),
]


def reciprocal_rank(ranked, relevant):
    return next((1 / p for p, d in enumerate(ranked, 1) if d in relevant), 0.0)


def recall_at_k(ranked, relevant, k):
    return len(set(ranked[:k]) & relevant) / len(relevant)


def precision_at_k(ranked, relevant, k):
    return len(set(ranked[:k]) & relevant) / k


def ndcg_at_k(ranked, relevant, k):
    dcg = sum(1 / math.log2(p + 1) for p, d in enumerate(ranked[:k], 1) if d in relevant)
    ideal = sum(1 / math.log2(p + 1) for p in range(1, min(len(relevant), k) + 1))
    return dcg / ideal


def eval_retriever(search, k=3):
    rows = []
    for question, doc_id, _ in GOLDEN:
        if doc_id is None:
            continue
        ranked = [CHUNKS[i].metadata["doc_id"] for i in search(question)]
        ranked = list(dict.fromkeys(ranked))         # one entry per document
        rows.append((recall_at_k(ranked, {doc_id}, k), reciprocal_rank(ranked, {doc_id})))
    n = len(rows)
    return {f"recall@{k}": round(sum(r[0] for r in rows) / n, 2),
            "mrr": round(sum(r[1] for r in rows) / n, 2)}


class Verdict(BaseModel):
    reason: str = Field(description="One short sentence, written before the verdict")
    faithful: bool = Field(description="True if every claim is supported by the documents")


def judge_faithful(answer, contexts):
    docs = "\n".join(CHUNKS[i].page_content for i in contexts)
    return llm.with_structured_output(Verdict).invoke(
        "Check if every claim in the answer is supported by the documents.\n"
        f"Documents:\n{docs}\n\nAnswer:{answer}")


def eval_answers():
    passed, failures = 0, []
    for question, doc_id, fact in GOLDEN:
        out = answer_question(question)
        if doc_id is None:
            ok = not out["sources"]
        else:
            ok = (fact.lower() in out["answer"].lower()
                  and judge_faithful(out["answer"], out["contexts"]).faithful)
        passed += ok
        if not ok:
            failures.append((question, out["answer"]))
    return {"pass_rate": round(passed / len(GOLDEN), 2), "failures": failures}


if __name__ == "__main__":
    for name, fn in [("keyword", keyword_search), ("vector", vector_search),
                     ("hybrid", hybrid_search), ("hybrid+rerank", retrieve)]:
        print(f"{name:14}", eval_retriever(fn))
    print(eval_answers())