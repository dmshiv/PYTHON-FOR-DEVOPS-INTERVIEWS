# 2026-05-19 04:12:01,102 [INFO] IP:192.168.1.55 Status:200 URL:/api/v1/devices
# 2026-05-19 04:12:03,415 [ERROR] IP:10.0.4.12 Status:500 URL:/api/v1/telemetry
# 2026-05-19 04:12:05,891 [WARN] IP:192.168.1.55 Status:404 URL:/api/v1/missing
# 2026-05-19 04:12:06,112 [ERROR] IP:10.0.4.12 Status:500 URL:/api/v1/telemetry
# 2026-05-19 04:12:09,001 [ERROR] IP:172.16.25.4 Status:500 URL:/api/v1/auth

import os

def analyze_logs(file_path):

    # Check whether file exists
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found.")
        return None, 0

    ip_counts = {}

    # Read file line-by-line (memory efficient)
    with open(file_path, "r") as file:

        for line in file:

            # Filter only Status:500 lines
            if "Status:500" in line:

                try:
                    # Extract IP address
                    right_part = line.split("IP:")[1]
                    ip_address = right_part.split(" ")[0]

                    # Count occurrences
                    ip_counts[ip_address] = ip_counts.get(ip_address, 0) + 1

                except IndexError:
                    # Skip malformed log lines
                    continue

    # No 500 errors found
    if not ip_counts:
        print("No Status:500 errors found.")
        return None, 0

    # Find highest occurring IP
    top_ip = max(ip_counts, key=ip_counts.get)
    count = ip_counts[top_ip]

    return top_ip, count


# ---------------- MAIN PROGRAM ----------------

# Path to log file
log_file_path = "log-file.txt"

# Function call
most_frequent_ip, total_errors = analyze_logs(log_file_path)

# Output
if most_frequent_ip:
    print(f"Top Offending IP: {most_frequent_ip}")
    print(f"Total 500 Errors: {total_errors}")