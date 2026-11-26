ip_count = {}

try:
    with open("access.log", "r") as file:

        for line in file:

            # Split line into words
            parts = line.split()

            # Skip empty/malformed lines
            if len(parts) == 0:
                continue

            # First column is IP
            ip = parts[0]

            # Count IP occurrences
            if ip in ip_count:
                ip_count[ip] += 1
            else:
                ip_count[ip] = 1

    # Print all IP counts
    print("\nIP Address Counts:\n")

    for ip, count in ip_count.items():
        print(f"{ip} -> {count}")

    # Find top offending IP
    top_ip = max(ip_count, key=ip_count.get)

    print(f"\nTop IP: {top_ip}")
    print(f"Requests: {ip_count[top_ip]}")

except FileNotFoundError:
    print("Log file not found!")

except Exception as e:
    print(f"Unexpected error: {e}")