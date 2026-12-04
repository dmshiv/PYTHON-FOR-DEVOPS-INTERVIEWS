# Import psutil library
# psutil helps us fetch system metrics like CPU, memory, disk etc.
import psutil


# try block prevents script from crashing unexpectedly
try:

    # Get current CPU usage percentage
    # interval=1 means:
    # monitor CPU usage for 1 second before returning value
    cpu_usage = psutil.cpu_percent(interval=1)

    # Print current CPU usage
    print(f"\nCurrent CPU Usage: {cpu_usage}%")

    # Check if CPU usage is greater than 80%
    # 80 is common warning threshold in production systems
    if cpu_usage > 80:

        # Alert message for high CPU usage
        print("WARNING: High CPU Usage!")

    else:

        # CPU usage within safe limits
        print("CPU usage normal")


# Generic exception handler
# Catches unexpected runtime errors
except Exception as e:

    print(f"Unexpected error: {e}")