#parse logs from a file location and print top errors top 3 or 2 like that 
#asked in apple and amazon interviews 

with open("/home/dom/PYTHON-DEVOPS-INTERVIEW-QQQ/Important_Q/Log-parsing-for-given-data/log-parsing/parsing-1/app.log", "r") as file:
    error_count = {}
    for line in file:
        if "ERROR" in line:
            message = line.split("ERROR")[1].strip()
            if message in error_count:
                error_count[message] += 1
            else:
                error_count[message] = 1

result = list(error_count.items())
result.sort(key=lambda x: x[1], reverse=True)

print(result[:3])
