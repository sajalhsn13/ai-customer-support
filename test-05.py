from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel

from llm import llm
from search import hybrid_search, rrf


class Queries(BaseModel):
    queries: list[str]


question = "bought last week, when do I get my cash"
plan = llm.with_structured_output(Queries).invoke(
    f"Write 3 short English search queries for a shop policy search:{question}")
print(plan.queries)
print(rrf([hybrid_search(q) for q in [question, *plan.queries]])[:3])