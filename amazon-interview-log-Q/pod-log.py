log_data = """
{"timestamp": "2026-05-19T04:12:01Z", "pod": "auth-service-7b9", "level": "INFO", "message": "User logged in"}
{"timestamp": "2026-05-19T04:12:03Z", "pod": "payment-api-5c4", "level": "ERROR", "message": "Database connection timeout"}
{"timestamp": "2026-05-19T04:12:05Z", "pod": "auth-service-7b9", "level": "WARN", "message": "High memory usage"}
{"timestamp": "2026-05-19T04:12:06Z", "pod": "payment-api-5c4", "level": "ERROR", "message": "Database connection timeout"}
{"timestamp": "2026-05-19T04:12:09Z", "pod": "order-srv-2x1", "level": "ERROR", "message": "Null pointer exception"}
"""


# [
#     ('pod: payment-api-5c4, status:ERROR, message: Database connection timeout', 2),
#     ('pod: auth-service-7b9, status:WARN, message: High memory usage', 1),
#     ('pod: order-srv-2x1, status:ERROR, message: Null pointer exception', 1),
# ]

error_counts = {}
lines = log_data.strip().split("\n")

for line in lines:
    if "ERROR" in line or "WARN" in line:
        message = line.split('"')[5] + ": " + line.split('"')[7] + ", status:" + line.split('"')[11] + ", " + line.split('"')[13] + ": " + line.split('"')[15]
####for detailed line split page 86 aws devops notes *************************
        if message in error_counts:
            error_counts[message] += 1
        else:
            error_counts[message] = 1

result = list(error_counts.items())

# Prints each tuple on its own line inside list brackets
# print("[")
# for item in result:
#     print(f"{item},")
# print("]")


#use above print format for result like this 

# [
# ('pod: payment-api-5c4, status:ERROR, message: Database connection timeout', 2),
# ('pod: auth-service-7b9, status:WARN, message: High memory usage', 1),
# ('pod: order-srv-2x1, status:ERROR, message: Null pointer exception', 1),
# ]



print (result)
#example of tuple print


# fruits = [("apple", 5), ("banana", 3)]

# ("apple", 5)  = each item 

# print("[")
# for item in fruits:
#     print(f"    {item},")
# print("]")


# [
#     ('apple', 5),
#     ('banana', 3),
# ]

# 1. What is an f-string?
# An f-string is a way to put a variable or Python expression directly inside a string.

# For example:
# name = "apple"

# print(f"My fruit is {name}")

# Output:
# My fruit is apple




