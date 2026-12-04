# Import psutil library
# Used for fetching system metrics
import psutil


# try block prevents unexpected crashes
try:

    # ---------------- CPU USAGE ----------------

    # Get CPU usage percentage over 1 second
    cpu_usage = psutil.cpu_percent(interval=1)

    # Print CPU usage
    print(f"\nCPU Usage: {cpu_usage}%")


    # ---------------- MEMORY USAGE ----------------

    # Fetch virtual memory statistics
    memory = psutil.virtual_memory()

    # memory.percent gives RAM usage percentage
    memory_usage = memory.percent

    # Print memory usage
    print(f"Memory Usage: {memory_usage}%")


    # ---------------- DISK USAGE ----------------

    # Get disk usage statistics for root filesystem "/"
    disk = psutil.disk_usage("/")

    # disk.percent gives disk usage percentage
    disk_usage = disk.percent

    # Print disk usage
    print(f"Disk Usage: {disk_usage}%")


    # ---------------- CPU ALERT ----------------

    # Check if CPU usage is too high
    if cpu_usage > 80:

        print("WARNING: High CPU Usage!")

    else:

        print("CPU usage normal")


    # ---------------- MEMORY ALERT ----------------

    # Check if memory usage exceeds threshold
    if memory_usage > 80:

        print("WARNING: High Memory Usage!")

    else:

        print("Memory usage normal")


    # ---------------- DISK ALERT ----------------

    # Check if disk usage exceeds threshold
    if disk_usage > 80:

        print("WARNING: High Disk Usage!")

    else:

        print("Disk usage normal")


# Generic exception handler
except Exception as e:

    print(f"Unexpected error: {e}")