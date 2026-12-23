from dotenv import load_dotenv
load_dotenv()

from typing import Literal
from pydantic import BaseModel

from llm import llm

messages = [
    ("system", "You are a polite shop assistant. Answer in one sentence."),
    ("user", "Hello!"),
]
reply = llm.invoke(messages)
print(reply.text)
print(reply.usage_metadata)          # কত token লাগল

for piece in llm.stream(messages):   # টুকরো টুকরো করে আসে
    print(piece.text, end="", flush=True)


class Ticket(BaseModel):
    category: Literal["refund", "delivery", "product", "other"]
    urgent: bool
    order_id: str | None


ticket = llm.with_structured_output(Ticket).invoke("I need a refund for JG-1002 today!")
print(ticket.category, ticket.order_id)