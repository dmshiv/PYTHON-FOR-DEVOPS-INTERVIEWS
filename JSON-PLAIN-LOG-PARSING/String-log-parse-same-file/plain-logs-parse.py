log_data = """
2026-05-19 04:12:01,102 [INFO] IP:192.168.1.55 Status:200 URL:/api/v1/devices
2026-05-19 04:12:03,415 [ERROR] IP:10.0.4.12 Status:500 URL:/api/v1/telemetry
2026-05-19 04:12:05,891 [WARN] IP:192.168.1.55 Status:404 URL:/api/v1/missing
2026-05-19 04:12:06,112 [ERROR] IP:10.0.4.12 Status:500 URL:/api/v1/telemetry
2026-05-19 04:12:09,001 [ERROR] IP:172.16.25.4 Status:500 URL:/api/v1/auth
"""

#[('IP:10.0.4.12,Status:500', 2), ('IP:192.168.1.55,Status:404', 1), ('IP:172.16.25.4,Status:500', 1)]

error_counts = {}
lines = log_data.strip().split("\n")

for line in lines:
    # Check for both ERROR and WARN
    if "ERROR" in line or "WARN" in line:
        message = line.split()[3] + "," + line.split()[4]  ## if u need empty sapce u just do " "

        ## ***vvvv as we r doing Eror and Warn at a time u have to do like this only line.split()[3] + "," + line.split()[4]
             #as per the outpuit u need if u do line.split("ERROR") URL :...also prints so mistake 

##even if asked only error u can do both ways depending on the outcome 
        
#2026-05-19  04:12:03,415 [ERROR] IP:10.0.4.12 Status:500 URL:/api/v1/telemetry
#         Output of 
        
        #line.split():  2 times yes 2 times and grabs what we want 

# Python
# [
#     "2026-05-19",  # Index 0
#     "04:12:03,415",  # Index 1
#     "[ERROR]",  # Index 2
#     "IP:10.0.4.12",  # Index 3
#     "Status:500",  # Index 4
#     "URL:/api/v1/telemetry",  # Index 5
# ]

        #[3]   takes our ip  "IP:10.0.4.12"
        # "," =  just need separator between IP and Status
        #[4] = takes our  "Status:500"
        
        if message in error_counts:
            error_counts[message] += 1  # if same error +1
        else:
            error_counts[message] = 1  # if new error count 1

result = list(error_counts.items())

print(result)
