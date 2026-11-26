
#this code even finds skipped alerts 
#that didn't had either severity of service 

import json

critical_count = 0
affected_services = []
skipped_alerts = 0

try:
    with open("large_alerts.json", "r") as file:
        data = json.load(file)

    for index, alert in enumerate(data.get("alerts", []), start=1):

        if "severity" not in alert:
            print(f"\nSkipped Alert #{index}")
            print(f"Service : {alert.get('service', 'Unknown')}")
            print("Reason  : Missing severity")
            skipped_alerts += 1
            continue

        if "service" not in alert:
            print(f"\nSkipped Alert #{index}")
            print(f"Severity : {alert.get('severity', 'Unknown')}")
            print("Reason   : Missing service")
            skipped_alerts += 1
            continue

        if alert["severity"] == "CRITICAL":
            critical_count += 1
            affected_services.append(alert["service"])

    print("\n-----------------------------------")
    print(f"\nTotal CRITICAL alerts: {critical_count}")

    print("\nAffected Services:")
    for service in affected_services:
        print(service)

    print(f"\nSkipped Alerts: {skipped_alerts}")

except FileNotFoundError:
    print("JSON file not found!")

except json.JSONDecodeError:
    print("Invalid JSON format!")

except Exception as e:
    print(f"Unexpected error: {e}")