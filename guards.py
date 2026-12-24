# file: guards.py
import re

from langchain.agents.middleware import PIIMiddleware, before_agent
from langchain.messages import AIMessage

REFUSAL = "I can only help with orders, products and policies."

INJECTION = re.compile(
    r"(ignore|forget|disregard)\b.{0,30}\b(instructions?|rules)"
    r"|(reveal|show|print)\b.{0,30}\bsystem prompt"
    r"|নির্দেশ\S*\s+(ভুলে|উপেক্ষা)", re.IGNORECASE)

LEAK = re.compile(r"\b(?:send|share|give|tell)\b.{0,20}\b(?:OTP|PIN|password)\b", re.IGNORECASE)


def looks_like_injection(text):
    return bool(INJECTION.search(text))


def safe_output(text):
    """Last check before the customer sees the reply."""
    return REFUSAL if LEAK.search(text) else text


@before_agent(can_jump_to=["end"])
def block_injection(state, runtime):
    if looks_like_injection(state["messages"][-1].text):
        return {"messages": [AIMessage(REFUSAL)], "jump_to": "end"}
    return None


hide_phone = PIIMiddleware("bd_phone", detector=r"(?<!\d)01[3-9]\d{8}(?!\d)", strategy="redact")
hide_card = PIIMiddleware("credit_card", strategy="redact")