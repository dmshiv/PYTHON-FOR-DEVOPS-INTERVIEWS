import random

def call_api():
    return random.choice([True, False, False]) # Simulates intermittent failure

attempts = 0
success = False

while attempts < 3 and not success:
    attempts += 1
    if call_api():
        success = True
        print(f"Success on attempt {attempts}")
    else:
        print(f"Attempt {attempts} failed")

if not success:
    print("Deployment failed after max retries")