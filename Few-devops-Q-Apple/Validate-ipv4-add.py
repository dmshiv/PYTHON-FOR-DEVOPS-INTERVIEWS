import ipaddress

ips = [
    "192.168.1.10",
    "10.0.0.1",
    "256.1.1.1",
    "192.168.1.abc",
    "172.16.0.5"
]

for ip in ips:
    if ipaddress.ip_address(ip).version == 4:
        print(f"{ip} is valid")
    else:
        print(f"{ip} is invalid")
        
#  ipaddress.ip_address(ip).version  gives 
 
#  "192... " => 192 
#  string to object
 
#  .version==4 checks if ipv4 or 6 
        
