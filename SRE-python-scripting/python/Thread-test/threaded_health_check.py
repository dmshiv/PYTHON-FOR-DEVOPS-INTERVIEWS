# Import requests library
# Used for sending HTTP requests to websites/APIs
import requests


# Import Thread class from threading module
# Each thread allows concurrent execution
from threading import Thread


# List of websites to monitor
# We will check all these websites simultaneously
urls = [
    "https://google.com",
    "https://github.com",
    "https://amazon.com"
]


# Function that checks whether website is reachable
# Each thread will execute this function
def check_website(url):

    # try block prevents program from crashing on request failures
    try:

        # Send GET request to website
        # timeout=5 prevents request from hanging forever
        response = requests.get(url, timeout=5)

        # Check if website responded successfully
        # HTTP 200 means success
        if response.status_code == 200:

            print(f"{url} is UP")

        else:

            # Website responded but with non-200 status
            # Example: 404, 500, 503 etc.
            print(f"{url} returned status code {response.status_code}")


    # Handles DNS failure / connection refused / server unreachable
    except requests.exceptions.ConnectionError:

        print(f"{url} is DOWN")


    # Handles slow/unresponsive websites
    except requests.exceptions.Timeout:

        print(f"{url} timed out")


    # Generic fallback exception handler
    except Exception as e:

        print(f"{url} -> Unexpected error: {e}")


# Empty list to store all thread objects
# Useful later for waiting on all threads
threads = []


# Loop through each URL in urls list
for url in urls:

    # Create a thread object
    #
    # target=check_website
    # means this function should run in thread
    #
    # args=(url,)
    # passes current URL into function
    #
    # comma important because Python tuple syntax
    thread = Thread(target=check_website, args=(url,))


    # Store thread inside list
    # Needed later for join()
    threads.append(thread)


    # Start thread execution
    # Without start(), thread never runs
    thread.start()


# Loop through all created threads
for thread in threads:

    # Wait for thread to complete
    #
    # Very important:
    # prevents main program from exiting early
    #
    # Without join():
    # script may terminate before threads finish
    thread.join()


# Print final completion message
# Executes only after all threads complete
print("\nAll health checks completed.")

# Why threads help?

# Without threads:

# Request 1 waits
# Then request 2
# Then request 3

# Slow.

# With threads:

# all requests happen simultaneously
# huge performance gain

# 4. Why join() SUPER IMPORTANT?
# thread.join()

# Makes main program WAIT.

# Without it:

# script may exit early
# monitoring incomplete

# VERY common interview question.

# 5. What is happening internally?

# Each thread:

# shares same process memory
# independently waits on network response

# OS scheduler switches between them efficiently.

# 6. Why threads good for I/O but not CPU-heavy work?

# Because of Python GIL.

# Threads excel for:

# APIs
# HTTP calls
# monitoring
# file/network waiting

# Not:

# heavy mathematical computation
# VERY COMMON follow-up interview question

# “What problems can threads cause?”

# Answers:

# race conditions
# deadlocks
# shared resource corruption