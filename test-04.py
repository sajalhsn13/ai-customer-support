from dotenv import load_dotenv
load_dotenv()

from search import hybrid_search, keyword_search, rrf, vector_search

print(rrf([["A", "C", "X"], ["B", "C", "A"]]))   # ['A', 'C', 'B', 'X']
print(keyword_search("JG-E42"))                  # প্রথমে error-e42-0
print(vector_search("Can I get my money back?")) # নিজে চালিয়ে দেখুন
print(hybrid_search("My BassPod shows JG-E42")) 