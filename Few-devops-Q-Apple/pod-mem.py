import json

raw_data = '[{"pod": "web-1", "ns": "prod", "mem_mb": 512}, {"pod": "db-1", "ns": "prod", "mem_mb": 1024}, {"pod": "test-1", "ns": "dev", "mem_mb": 256}]'

pods = json.loads(raw_data)
prod_mem = sum(p["mem_mb"] for p in pods if p["ns"] == "prod")

print(prod_mem)
# Output: 1536