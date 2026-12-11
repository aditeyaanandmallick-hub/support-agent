from helpers import find_order_id, get_order
from gate import check_handoff

tests = [
    ("Where is my order 1001?", "answer"),
    ("What is your return policy?", "answer"),
    ("Where is order 9999?", "handoff"),
    ("I want a refund for order 1002", "handoff"),
    ("I will sue you people", "handoff"),
    ("Let me talk to a human", "handoff"),
    ("This is the worst service ever", "handoff"),
]

passed = 0
for message, expected in tests:
    order_id = find_order_id(message)
    order = get_order(order_id)
    reason = check_handoff(message, order, order_id)
    result = "handoff" if reason else "answer"
    ok = "PASS" if result == expected else "FAIL"
    if result == expected:
        passed += 1
    print(ok, "|", message, "->", result, "|", reason)

print(passed, "of", len(tests), "passed")