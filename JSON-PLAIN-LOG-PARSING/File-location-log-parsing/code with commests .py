with open("/home/dom/PYTHON-DEVOPS-INTERVIEW-QQQ/Important_Q/Log-parsing-for-given-data/log-parsing/parsing-1/app.log", "r") as file:
    #open at file at so and so location and get into read mode 


# with automatically closes the file.

error_count  = { }
#lines = log_data.strip().split("\n")
#this is not needed as python reading line by line it auto matically does the splitting .
for line in lines :
    if "ERROR" in line :
        message = line.split("ERROR")[1].strip()
 ###HERE strip ()? why 
#2024-01-15 08:23:05 ERROR Timeout connecting to 10.1.2.1
#code : message = line.split("ERROR")[1] output shall be 
#" Timeout connecting to 10.1.2.1\n"   #\n means go to next line 
#"..Timeout  thats the empty space between  " and Timeout 
#strip () converts " Timeout  to "Timeout #no space 


        
        if message in error_count :
            error_count[message] +=1 
        else:
            error_count[message] = 1
# result = list (error_count.items())
# print(result)
result = list(error_count.items())
# result = [
            # x[0]                            x[1]
#     (" Timeout connecting to 10.1.2.1",      3           ),
#     (" Authentication failed for user admin", 2),
#     (" Disk error", 5)
# ]
result.sort(key=lambda x: x[1], reverse=True)

# Take each item (x) and look at its second value (x[1]).

# Python uses that second value to decide the sorting order.

# here why use sort ? ascending order 1 2 3 ....
    
# For example:
# Error	Count
# Timeout	-3
# Authentication	-2
# Disk error	-5

# reverse=True ? decending order highest to lowest 5 ,3 2 ,.......etc 
# disk error - 5
# auth - 2
print(result[:1])  ##print highest error top 1 