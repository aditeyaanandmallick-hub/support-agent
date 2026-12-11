import json
from helpers import build_facts

print(json.dumps(build_facts("Where is my order 1001?"), indent=2))