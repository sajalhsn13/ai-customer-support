from dotenv import load_dotenv
load_dotenv()

from rag import answer_question

for q in ["Can I return opened earbuds?", "Do you sell laptops on installment?"]:
    out = answer_question(q)
    print(q, "->", out["answer"], out["sources"])