from agent import handle

questions = [
    "Where is my order 1001?",
    "What is your return policy?",
    "How long is the warranty on my order 1002?",
    "I want a refund for 1002",
    "Is the moon made of cheese?",
]

for q in questions:
    result = handle(q)
    print("Q:", q)
    print("   action:", result["action"], "| reason:", result.get("reason"))
    print("   answer:", result["answer"])
    print()