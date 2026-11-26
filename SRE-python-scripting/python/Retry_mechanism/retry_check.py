# Import requests library for HTTP calls
import requests

# Import time module for sleep/delay
import time


# Website/API to check
url = "https://google.com"


# Maximum retry attempts
max_retries = 3


# Loop through retry attempts
for attempt in range(max_retries):

    try:

        # Send GET request
        # timeout prevents hanging forever
        response = requests.get(url, timeout=5)

        # Success condition
        if response.status_code == 200:

            print(f"\n{url} is UP")

            # Exit loop because request succeeded
            break

        else:

            print(f"Received status code: {response.status_code}")


    # Handle connection failures
    except requests.exceptions.ConnectionError:

        print(f"\nConnection failed on attempt {attempt + 1}")


    # Handle timeout failures
    except requests.exceptions.Timeout:

        print(f"\nRequest timed out on attempt {attempt + 1}")


    # Generic fallback exception handler
    except Exception as e:

        print(f"\nUnexpected error: {e}")


    # Exponential backoff calculation
    # attempt=0 → 2^0 = 1 sec
    # attempt=1 → 2^1 = 2 sec
    # attempt=2 → 2^2 = 4 sec
    wait_time = 2 ** attempt

    print(f"Retrying in {wait_time} seconds...\n")

    # Pause before retrying
    time.sleep(wait_time)


# Executes only if loop never breaks successfully
else:

    print("\nAll retry attempts failed!")

    