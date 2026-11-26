#Q.

logs = ["INFO server started", "ERROR db timeout", "INFO user login", "ERROR disk full"]

counts = {}
for log in logs:
    level = log.split()[0]

 #INFO server started becomes [INFO ,server ,started]
                               #0 
    
    counts[level] = counts.get(level, 0) + 1

    #if there is an error give me else give me 0 ,1 already there just add it 

print(counts)
# Output: {'INFO': 2, 'ERROR': 2}
