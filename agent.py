import os
import json
from dotenv import load_dotenv
from openai import OpenAI

from helpers import find_order_id, get_order, build_facts
from gate import check_handoff

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)
MODEL = os.getenv("MODEL")


def make_handoff(reason):
    return {
        "action": "handoff",
        "reason": reason,
        "answer": "I'm passing this to our support team so a person can help you properly. "
                  "They will contact you soon.",
    }


def ask_ai(message, facts):
    prompt = f"""You are a polite customer support assistant for an online store.

RULES:
1. Use ONLY the facts below. Never invent order details, dates or policies.
2. If the facts contain an "order" section, that order EXISTS and you must use it.
3. If the customer asks about order status, answer with the "status" field.
4. Only choose "handoff" if the facts truly do not answer the question.

FACTS:
{json.dumps(facts, indent=2)}

CUSTOMER MESSAGE:
{message}

Reply with JSON only, no extra text, in exactly this shape:
{{"answer": "short friendly reply", "action": "answer or handoff", "reason": "why"}}"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return response.choices[0].message.content


def parse_ai_reply(text):
    """Pull the JSON out of the AI's reply. Return None if it is unreadable."""
    try:
        start = text.index("{")
        end = text.rindex("}") + 1
        data = json.loads(text[start:end])
        if data.get("action") in ("answer", "handoff") and data.get("answer"):
            return data
    except Exception:
        pass
    return None


def handle(message):
    order_id = find_order_id(message)
    order = get_order(order_id)

    # Layer 1: code rules decide if we must stop
    reason = check_handoff(message, order, order_id)
    if reason:
        return make_handoff(reason)

    # Layer 2: the AI writes the reply from the fact sheet
    facts = build_facts(message)
    try:
        raw = ask_ai(message, facts)
    except Exception as error:
        return make_handoff(f"AI service error: {error}")

    # Layer 3: if the AI reply is broken, stop safely
    data = parse_ai_reply(raw)
    if data is None:
        return make_handoff("AI reply was unreadable")

    if data["action"] == "handoff":
        return make_handoff(data.get("reason", "AI was not sure"))

    return data