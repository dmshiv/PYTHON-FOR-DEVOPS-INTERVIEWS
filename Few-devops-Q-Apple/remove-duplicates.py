Q.
items = ["node-1", "node-2", "node-1", "node-3", "node-2"]
                 #item
                

uniq_ele = set()  
duplicates = {item for item in items if item in uniq_ele or uniq_ele.add(item)}

#{item for item in items if item in uniq_ele or uniq_ele.add(item)} called as set comprehension


#*** item for   ,item before for ???? tells python what to store in set ()*****************

#items = ["node-1", "node-2", "node-1", "node-3", "node-2"] --loop each item 
#if item is there in uniq_ele ? No - then add it to uniq_ele

# seen = {"node-1", "node-2"}

# No duplicate added.


##if item is there in uniq_ele ? YES set () cant accept it so 

#*** mark it as duplicate 

# seen = {"node-1", "node-2"}

# duplicates = {"node-1"}

###set ?

#set() ---------we say as 	Empty set
# {1, 2, 3} ------also a Set
# {x for x in items}	called as Set comprehension so creates a set 

#{item for item in items if item in uniq_ele or uniq_ele.add(item)} called as set comprehension
#**********
#Remember: {} alone means an empty dictionary, but {...} 
#with values or a comprehension can create a set.

#duplicates = {"node-1", "node-2"}  set to list ? ['node-1', 'node-2']

print(list(duplicates))

# Output: ['node-1', 'node-2']


##########2nd way 

hosts = ["web-01", "web-02", "web-01", "web-03", "web-02"]

unq = list (dict.fromkeys (hosts)                    )
print(unq)
# Output: ['web-01', 'web-02', 'web-03']
#ython dictionaries cannot have duplicate keys and preserve insertion order in 
#modern Python versions. 
#Passing a list through dict.fromkeys() strips duplicates while keeping order intact.