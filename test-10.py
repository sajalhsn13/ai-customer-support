from dotenv import load_dotenv
load_dotenv()

from evals import ndcg_at_k, precision_at_k, recall_at_k, reciprocal_rank

ranked, relevant = ["a", "b", "c", "d"], {"b", "d"}
print("recall@3   ", recall_at_k(ranked, relevant, 3))              # 0.5
print("precision@3", round(precision_at_k(ranked, relevant, 3), 2)) # 0.33
print("RR         ", reciprocal_rank(ranked, relevant))             # 0.5
print("nDCG@3     ", round(ndcg_at_k(ranked, relevant, 3), 2))      # 0.39