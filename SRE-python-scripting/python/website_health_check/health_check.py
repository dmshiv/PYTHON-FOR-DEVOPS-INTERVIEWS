import requests

# List of websites to check
urls = [
    "https://google.com",
    "https://github.com",
    "https://fake-site-123.com"
]

for url in urls:

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            print(f"{url} is UP")

        else:
            print(f"{url} returned status code {response.status_code}")

    except requests.exceptions.Timeout:
        print(f"{url} timed out!")

    except requests.exceptions.ConnectionError:
        print(f"{url} is DOWN!")

    except Exception as e:
        print(f"{url} -> Unexpected error: {e}")

#         Why catch specific exceptions?

# Better observability.

# Differentiate:

# DNS issue
# connection refused
# timeout
# SSL problem