import requests

urls  = [
    "https://myapp.example.com/health",
    "https://<eks-api-endpoint>/readyz",
    "https://argocd.example.com/api/health",
    "http://prometheus.example.com/-/healthy",
    "https://grafana.example.com/api/health"
]

for url in urls:

    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        print(f"{url} is UP :{response.status_code}")
    else:
        print(f"{url} is DOWN : {response.status_code}")

# https://myapp.example.com/health - UP - HTTP 200
# https://argocd.example.com/api/health - DOWN - HTTP 503
