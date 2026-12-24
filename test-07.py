from dotenv import load_dotenv
load_dotenv()

from agent import build_agent, chat, decide

agent = build_agent()
print(chat(agent, "Where is order JG-1001?", customer_id="c1", thread_id="a"))
print(chat(agent, "Where is order JG-2001?", customer_id="c1", thread_id="a"))  # c2-এর order

waiting = chat(agent, "I want a refund for JG-1002, it is broken", "c1", "b")
print(waiting)                      # needs_approval হওয়ার কথা
if waiting["status"] == "needs_approval":
    print(decide(agent, "approve", "c1", "b"))