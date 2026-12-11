PRODUCTS = {
    "earbuds": {"name": "Pulse Earbuds", "price": 1999, "warranty": "1 year"},
    "bottle": {"name": "SteelSip Bottle", "price": 599, "warranty": "6 months"},
}

ORDERS = {
    "1001": {"email": "a@x.com", "item": "earbuds", "amount": 1999, "placed": "2026-12-01"},
    "1002": {"email": "b@x.com", "item": "bottle", "amount": 599, "placed": "2026-12-05"},
}

POLICY = """
RETURNS: 7 days from delivery, unused items only.
REFUNDS: processed in 5-7 working days after the return is received.
SHIPPING: delivery in 3-5 working days.
CANCELLATION: allowed before dispatch only.
"""

def order_status(order_id):
    statuses = {"1001": "Out for delivery", "1002": "Packed"}
    return statuses.get(order_id)