##Q asked in Interview  at amazon and apple 

# Given a log file as a multiline string, extract all unique error messages and count how many times each occurred.

# Return them sorted by frequency (most common first).

log_data = """
2024-01-15 08:23:01 INFO Connection established to 10.1.1.1
2024-01-15 08:23:05 ERROR Timeout connecting to 10.1.2.1
2024-01-15 08:24:01 INFO Health check passed
2024-01-15 08:25:12 ERROR Authentication failed for user admin
2024-01-15 08:26:01 ERROR Timeout connecting to 10.1.2.1
2024-01-15 08:27:15 WARN Disk usage at 90%
2024-01-15 08:28:15 ERROR Timeout connecting to 10.1.2.1
2024-01-15 08:29:00 ERROR Authentication failed for user admin
"""

# Return:[("Timeout connecting to 10.1.2.1", 3), ("Authentication failed for user admin", 2)]

error_counts = {} 

# Split the multiline string into individual lines
lines = log_data.strip().split("\n")

#log_data.strip()  remove extra spaces " hi " to "hi"

#split("\n")  goes by each line

# Process line by line
for line in lines:
    # We only care about lines containing "ERROR"
    if "ERROR" in line:
        # Split the line by "ERROR " to isolate the message on the right side
        message = line.split("ERROR ")[1] ## i want all after error 
        
# *****VVV hey if u r targeting only one ERROR then u can use  line.split("ERROR ")[1] which is easy 
# if u r targetting 2 things ERROR ,WARN ..etc then u need to do line.split()[3]+ " ,"+.....like that 
        

#line = "2024-01-15 08:23:05 ERROR Timeout connecting to 10.1.2.1"

#Split result = ["2024-01-15 08:23:05 ", "Timeout connecting to 10.1.2.1"]

#Resulting value of message: "Timeout connecting to 10.1.2.1"

#our dictionary

#error_counts = {
  #  "Timeout connecting to 10.1.2.1": 3,
 #   "Authentication failed for user admin": 2,
#}
      
        # Count the occurrences
        if message in error_counts:
            error_counts[message] += 1  #if same error +1
        else:
            error_counts[message] = 1  #if new error count 1

# Convert the dictionary into a list of (message, count) tuples
result = list(error_counts.items())

# 1.

#our dictionary from up.        |

#error_counts = {
  #  "Timeout connecting to 10.1.2.1": 3,
 #   "Authentication failed for user admin": 2,
#}

# 2.

#making our dictionary as a tuple 
#and 
#error_counts.items does that it converts our above dictionary into tuple with a key-val

#dict_items([
  #  ("Timeout connecting to 10.1.2.1", 3),#tuple with key-val
 #   ("Authentication failed for user admin", 2),
#])#whole is also a tuple 

#3.

#list: making them a list of tuples with - key-val
#just removes ]) ,) from above as it need to make list 
# [
#     ("Timeout connecting to 10.1.2.1", 3), #tuple key-va
#     ("Authentication failed for user admin", 2),
# ]#list

print(result)


##ouput : [('Timeout connecting to 10.1.2.1', 3), ('Authentication failed for user admin', 2)]


