# Import subprocess module
# Allows Python to run Linux commands
import subprocess


# try block prevents script crash if kubectl fails
try:

    # Run kubectl command
    #
    # subprocess.run executes shell command
    #
    # capture_output=True
    # captures terminal output into Python
    #
    # text=True
    # converts output from bytes to normal string
    result = subprocess.run(
        ["kubectl", "get", "pods"],
        capture_output=True,
        text=True
    )


    # Store command output
    output = result.stdout


    # Split output into lines
    #
    # Example:
    # pod1 Running
    # pod2 CrashLoopBackOff
    #
    # becomes list of lines
    lines = output.splitlines()


    # Print heading
    print("\nChecking unhealthy pods...\n")


    # Loop through each line
    for line in lines:

        # Check for unhealthy pod states
        if "CrashLoopBackOff" in line or "Error" in line:

            # Print unhealthy pod info
            print(line)


# Handles kubectl not installed
except FileNotFoundError:

    print("kubectl command not found!")


# Generic fallback exception handler
except Exception as e:

    print(f"Unexpected error: {e}")