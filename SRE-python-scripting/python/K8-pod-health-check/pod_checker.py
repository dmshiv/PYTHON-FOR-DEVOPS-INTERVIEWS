
import subprocess

log_data = subprocess.run(
    ["kubectl", "get", "pods", "-A"],
    capture_output=True,
    text=True
)

#     0         1            2         3
# NAMESPACE   NAME          READY   STATUS
# default     nginx-123     1/1     Running
# default     payment-456   0/1     CrashLoopBackOff

#kubectl get ...=> output => stored in log_data (variable)
#and accessed by log_data.stdout

error_counts = {}

lines = log_data.stdout.strip().split("\n")

for line in lines:

    if "CrashLoopBackOff" in line or "ImagePullBackOff" in line:

        message = line.split()[1] + ", " + line.split()[3]

        if message in error_counts:
            error_counts[message] += 1

        else:
            error_counts[message] = 1

# {
#     "payment-456, CrashLoopBackOff": 3,
#     "frontend-123, ImagePullBackOff": 1,
#     "backend-789, CrashLoopBackOff": 1
# }
result = list(error_counts.items())

result.sort(key=lambda x:x[1] ,reverse = True)
print (result[:3])    

# final output 
# [
#  ('payment-456, CrashLoopBackOff', 15),
#  ('frontend-789, ImagePullBackOff', 10),
#  ('backend-123, CrashLoopBackOff', 7)
# ]

