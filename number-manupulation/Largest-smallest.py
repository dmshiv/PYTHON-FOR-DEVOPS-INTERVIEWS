#find largest number 

num = [10,25,5,40,15]

largest = num [0]

for i in range (len(num)):
    if num[i] > largest:
        largest = num[i]
print (f" largest num : {largest}")   #print (largest) also works 


# or u can do this way too 

num = [10,25,5,40,15]

num.sort()

print (num[-1])


##ok can u pick 2nd largest ?
num = [10,25,5,40,15]

num.sort() # # Sorts the list to: [5, 10, 15, 25, 40]
print(num[-2])#picks 25

#find smallest num

num = [10,25,5,40,15]

smallest = num [0]

for i in range (len(num)):
    if num[i] < smallest:
        smallest = num[i]
print (f" smallest num : {smallest}")

# or u can do this way too 

num = [10,25,5,40,15]

num.sort()

print (num[0])



#print all num > 3

num = [1,2,3,4,5]

for i in range(len(num)):
    if num[i] > 3:
        print ( num[i])
  
