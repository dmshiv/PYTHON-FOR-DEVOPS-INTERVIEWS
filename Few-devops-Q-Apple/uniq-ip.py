logs = [
    "192.168.1.10 - - [19/May/2026] GET /index.html",
    "10.0.0.5 - - [19/May/2026] POST /api/login",
    "192.168.1.10 - - [19/May/2026] GET /dashboard",
    "10.0.0.88 - - [19/May/2026] GET /health"
]

# Pull the first word (IP) and put it in a set to avoid duplicates
unique_ips = {line.split()[0] for line in logs}

print(unique_ips)

# Using { ... } (a set comprehension instead of a list) 
# automatically filters out duplicate IPs for free.

# line.split()[0] safely grabs the very first token in the string (the IP)
# without caring about extra spaces or formatting.