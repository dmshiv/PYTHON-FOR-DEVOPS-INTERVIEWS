#same like log parsing only  just 2 extra steps 
import subprocess

log_data = subprocess.run(
    ["kubectl", "get", "pods", "-A"],
    capture_output=True,  ##CAPTURES the kube get ...output .........1
    text=True   ##return captured output as normal readable string...2 and stores in log_data variable  
)

#     0         1            2         3
# NAMESPACE   NAME          READY   STATUS
# default     nginx-123     1/1     Running
# default     payment-456   0/1     CrashLoopBackOff

error_counts = {}

lines = log_data.stdout.strip().split("\n")  ##log_data has content ot access it we need stdout 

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

