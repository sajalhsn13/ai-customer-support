import math


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))


refund = [0.9, 0.1, 0.0]
money_back = [0.8, 0.2, 0.1]
earbuds = [0.0, 0.2, 0.9]
print(round(cosine(refund, money_back), 2))   # 0.98, অর্থ কাছাকাছি
print(round(cosine(refund, earbuds), 2))      # 0.02, অর্থ দূরে