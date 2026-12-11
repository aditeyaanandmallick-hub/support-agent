import re
from data import PRODUCTS, ORDERS, POLICY, order_status


def find_order_id(message):
    """Look for a 4-digit number in the message."""
    match = re.search(r"\b(\d{4})\b", message)
    if match:
        return match.group(1)
    return None


def get_order(order_id):
    """Return the order details, or None if it doesn't exist."""
    if order_id is None:
        return None
    return ORDERS.get(order_id)


def build_facts(message):
    """Collect every fact the bot is allowed to use."""
    facts = {"policy": POLICY}
    order_id = find_order_id(message)
    order = get_order(order_id)

    if order:
        facts["order"] = {"order_id": order_id}
        facts["order"].update(order)
        facts["order"].pop("email", None)
        facts["order"]["status"] = order_status(order_id)
        facts["product"] = PRODUCTS[order["item"]]

    return facts