# 2026-05-20 10:15:22 ERROR Database connection failed
# 2026-05-20 10:15:25 INFO User login successful
# 2026-05-20 10:15:30 ERROR Timeout while calling API

# Import regex module
# Python's built-in regex library
import re


# try block for safe execution
try:

    # Open log file
    with open("regex_logs.log", "r") as file:

        # Loop through file line-by-line
        for line in file:

            # Check if line contains ERROR
            if "ERROR" in line:

                # Regex pattern:
                #
                # \d = digit
                # {4} = exactly 4 digits
                #
                # Pattern matches:
                # YYYY-MM-DD HH:MM:SS
                #
                match = re.search(
                    r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}",
                    line
                )

                # If regex match found
                if match:

                    # Print matched timestamp
                    print(match.group())


# File missing handling
except FileNotFoundError:

    print("Log file not found!")


# Generic exception handler
except Exception as e:

    print(f"Unexpected error: {e}")