import psutil

cpu_usage = psutil.cpu_percent(interval=1)

print(f"\nCurrent CPU Usage: {cpu_usage}%")

if cpu_usage > 80:
    print("WARNING: High CPU Usage!")
else:
    print("CPU usage normal")


# This works perfectly fine.
# 2. Then why do we use try-except?
# Imagine the following situations:
# - The psutil library is not installed.
# - The script encounters a permission issue.
# - An unexpected runtime error occurs while fetching metrics.
# Without exception handling, Python will stop execution and display a traceback.

# With try-except, we can handle the error gracefully.
