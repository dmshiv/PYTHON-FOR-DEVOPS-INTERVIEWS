#Q.

servers = [("web-01",      "UP"), ("web-02", "DOWN"), ("db-01", "DOWN")]
             #server       #status

count = {}
for server, status in servers:
    count.setdefault(status, []).append(server)

    #status in set.....mean if there is anything give it 

#("web-01",      "UP")
#   #server       #status
   
# count.setdefault(status, []).append(server)

# count.setdefault("UP", []).append("web-01")

##setdefault() -- key missing create list ,if alreay give existing 

##****so initially does count = {} has "UP" ? NO so creates a Empty list 

#how ? count.setdefault("UP", []) ------gives {"UP": []} 

#append("web-01")----gives {"UP": ["web-01"]}

#if u do same line again ---count.setdefault("UP", []).append("web-02")
# count.setdefault("UP", []).append("web-02")
# Python finds "UP" already exists, so it uses the existing list and adds "web-02".
# {'UP': ['web-01', 'web-02']}


print(count)
# Output: {'UP': ['web-01'], 'DOWN': ['web-02', 'db-01']}