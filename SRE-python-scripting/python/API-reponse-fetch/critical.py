# You need to write a script that calls a internal monitoring endpoint:
#  [https://api.intersight.local/v1/alerts](https://api.intersight.local/v1/alerts). 
#  This API returns a JSON array of active system alerts. 
#  Your script needs to parse the response and print out the total number of alerts
#   that have a severity level of "CRITICAL".

# Import the requests library
# Used for making HTTP/API calls
import requests

# API endpoint that returns monitoring alerts
url = "https://api.intersight.local/v1/alerts"

# try block is used to handle possible runtime errors safely
try:

    # Send HTTP GET request to the API
    # This fetches alert data from the server
    response = requests.get(url)

    # Check if HTTP response status is successful
    # If status code is 4xx/5xx, this raises an exception
    response.raise_for_status()
#     Checks HTTP status code.
# If API returns:
# 200 → success
# 404, 500, etc → throws error

    # Convert JSON response into Python objects
    # Usually becomes a list of dictionaries
    alerts = response.json()
#     API returns JSON as plain text/string:

# [
#   {"severity": "CRITICAL"},
#   {"severity": "INFO"}
# ]

# This is just text coming over network.

# After:

# alerts = response.json()

# Python converts it into real Python objects:

# [
#     {'severity': 'CRITICAL'},
#     {'severity': 'INFO'}
# ]

# Now Python understands it as:

# list ([])
# dictionaries ({})

    # Variable to store count of CRITICAL alerts
    critical_count = 0

    # Loop through every alert returned by API
    for alert in alerts:

        # Check whether alert severity is CRITICAL
        # .get() safely fetches key value without crashing
        if alert.get("severity") == "CRITICAL":

            # Increase counter by 1
            critical_count += 1

    # Print total number of CRITICAL alerts found
    print(f"Total CRITICAL alerts: {critical_count}")

# Handles API/network related errors
# Example:
# - Connection failed
# - Timeout
# - 404 Not Found
# - 500 Internal Server Error
except requests.exceptions.RequestException as error:

    # Print actual error message
    print(f"API request failed: {error}")

# Handles invalid JSON parsing errors
# Happens if API returns bad/non-JSON response
except ValueError:

    # Print parsing error message
    print("Failed to parse JSON response.")