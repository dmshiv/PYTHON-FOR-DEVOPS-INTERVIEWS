



##code to read and understand 



# Import Python's built-in JSON module
# This helps us read and parse JSON data
import json


# Variable to store number of CRITICAL alerts
# Starts from 0 because we haven't counted anything yet
critical_count = 0


# Empty list to store names of affected services
# Example: auth, payment, db etc.
affected_services = []


# try block is used because file reading and JSON parsing can fail
# Prevents script from crashing abruptly
try:

    # Open alerts.json file in read mode ("r")
    # 'with open' automatically closes file after use
    # Better than manually doing file.close()
    with open("alerts.json", "r") as file:

        # Read JSON data from file and convert into Python dictionary
        # json.load() parses JSON into Python objects
        data = json.load(file)

# {'alerts': [
# #     {'service': 'auth', 'severity': 'CRITICAL'},
# #     {'service': 'db', 'severity': 'WARNING'},
# #     {'service': 'payment', 'severity': 'CRITICAL'},
# #     {'service': 'cache', 'severity': 'INFO'}
# # ]}

    # Access "alerts" list from JSON data
    # Loop through each alert one by one

#What does .get() do?
#fetch and check if its there or not ? 

    for alert in data.get("alerts", []):


# So if the JSON is:

# data = {
#     "status": "OK"
# }

# then

# data.get("alerts", [])

# returns:

# []

# Now Python does:

# for alert in []:

# There are no items to loop over, so the loop simply ends.

# No exception. No crash.

        # Check if alert severity is CRITICAL
        # We only care about critical production issues
        if alert.get("severity") == "CRITICAL":

# Since "severity" doesn't exist,

# alert.get("severity")

# returns:

# None

# Python checks:

# None == "CRITICAL"

# which is simply:

# False

            # Increase counter by 1
            critical_count += 1
# {
#     'alerts': [
#         {'service': 'auth', 'severity': 'CRITICAL'},
#         {'service': 'db', 'severity': 'WARNING'},
#         {'service': 'payment', 'severity': 'CRITICAL'},
#         {'service': 'cache', 'severity': 'INFO'}
#     ]
# }
            # Store affected service name into list
            # Example: auth, payment
            affected_services.append(alert.get("service", "Unknown"))


# Suppose one alert is:

# alert = {
#     "service": "auth",
#     "severity": "CRITICAL"
# }

# Then:

# alert.get("service", "Unknown")

# returns:

# "auth"

# So Python executes:

# affected_services.append("auth")

# Now your list becomes:

# ["auth"]
# Another example

# Suppose the API returns:

# alert = {
#     "severity": "CRITICAL"
# }

# Notice "service" is missing.

# Now:

# alert.get("service", "Unknown")

# tries to find "service".

# It doesn't exist.

# So instead of throwing a KeyError, it returns the default value you provided:

# "Unknown"

# So Python executes:

# affected_services.append("Unknown")

# Now the list becomes:

# ["auth", "Unknown"]

# That's why .get(key, default) is useful—it provides a fallback value.

    # Print total number of critical alerts
    print(f"\nTotal CRITICAL alerts: {critical_count}")

    # Print heading
    print("\nAffected services:")

    # Loop through affected services list
    # Print each service name
    for service in affected_services:
        print(service)



# FileNotFoundError and json.JSONDecodeError are fixed exception
#  class names defined by Python. You cannot rename or modify them.



# Handles case where alerts.json file does not exist
except FileNotFoundError:

    print("JSON file not found!")


# Handles broken/invalid JSON format
# Example: missing commas/brackets in JSON
except json.JSONDecodeError:

    print("Invalid JSON format!")


# Handles missing keys
# Example:
# alert["severity"] fails if severity field absent
except KeyError as e:

    print(f"Missing key: {e}")


# Generic fallback exception handler
# Catches unexpected runtime issues
except Exception as e:

    print(f"Unexpected error: {e}")