REFUND_LIMIT = 5000

RISKY_WORDS = [
    "lawyer", "sue", "court", "consumer forum", "legal",
    "fraud", "scam", "cheat", "police",
    "injured", "burn", "allergic", "unsafe", "hospital",
]

ANGRY_WORDS = ["worst", "useless", "idiots", "disgusting", "pathetic"]

HUMAN_WORDS = ["human", "real person", "manager", "supervisor", "talk to someone"]

MONEY_WORDS = ["refund", "compensation", "money back", "reimburse"]


def contains_any(text, words):
    """True if any word from the list appears in the text."""
    for word in words:
        if word in text:
            return True
    return False


def check_handoff(message, order, order_id_in_message):
    """
    Returns a reason (text) if a human must take over.
    Returns None if the bot is allowed to answer.
    """
    text = message.lower()

    if contains_any(text, RISKY_WORDS):
        return "Legal, fraud or safety concern"

    if contains_any(text, HUMAN_WORDS):
        return "Customer asked for a human"

    if contains_any(text, ANGRY_WORDS):
        return "Customer is very upset"

    if order_id_in_message and order is None:
        return "Order number not found"

    if contains_any(text, MONEY_WORDS):
        if order is None:
            return "Refund request without a verifiable order"
        if order["amount"] > REFUND_LIMIT:
            return "Refund above the limit needs a human"
        return "Refund decisions need a human"

    return None