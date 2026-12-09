servers = [("web-1", 45.2), ("db-1", 92.8), ("api-1", 12.1)]

# Sort by CPU usage (index 1 of tuple) descending
top_consumers = sorted(servers, key=lambda x: x[1], reverse=True)

print(top_consumers)
# Output: [('db-1', 92.8), ('web-1', 45.2), ('api-1', 12.1)]