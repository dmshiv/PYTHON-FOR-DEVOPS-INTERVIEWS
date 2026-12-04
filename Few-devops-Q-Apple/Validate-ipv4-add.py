def is_valid_ip(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    return all(part.isdigit() and 0 <= int(part) <= 255 for part in parts)

print(is_valid_ip("192.168.1.1"))  # True
print(is_valid_ip("256.0.0.1"))    # False