import psutil

cpu_usage = psutil.cpu_percent(interval=1)
# mem_usage = psutil.virtual_memory().percent
# disk_usage = psutil.disk_usage ('/').percent

print(f"CPU usage = {cpu_usage}%")

if cpu_usage > 80:
    print("WARNING: High CPU usage!")
else:
    print("CPU usage normal")



import psutil

mem_usage = psutil.virtual_memory().percent

print(f"Memory usage = {mem_usage}%")

if mem_usage > 80:
    print("WARNING: High memory usage!")
else:
    print("Memory usage normal")


import psutil

disk_usage = psutil.disk_usage('/').percent

print(f"Disk usage = {disk_usage}%")

if disk_usage > 80:
    print("WARNING: High disk usage!")
else:
    print("Disk usage normal")

# This works perfectly fine.
# 2. Then why do we use try-except?
# Imagine the following situations:
# - The psutil library is not installed.
# - The script encounters a permission issue.
# - An unexpected runtime error occurs while fetching metrics.
# Without exception handling, Python will stop execution and display a traceback.

# With try-except, we can handle the error gracefully.
