
#print odd numbers 
num = [1,2,3,4,5,6,7,8,9,10]

for i in range (len(num)):
    if num [i] % 2 == 0:
        continue
    print (f" odd numbers are : {num[i]}")



#print even num

num = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(num)):
    if num[i] % 2 == 0:
        print(f"Even numbers are: {num[i]}")  



##ok same but count how many even are there ?

num = [1,2,3,4,5,6,7,8,9,10]

count = 0

for i in range(len(num)):
    if num[i] % 2 == 0:
        count = count +1
        print(num[i]) 
print(count)       

#num divisible by 3 

num = [1,2,3,4,5,6,7,8,9,10]

for i in range(len(num)):
    if num[i] % 3 == 0:
        print ( num[i])
  


###********

#Separate even and odd and insert them in a list and print **** int Q

num = [1,2,3,4,5,6,7,8,9,10]

even = []
odd = []

for i in range (len(num)):
    if num [i] % 2 == 0:
        even.append(num[i])
    else:
        odd.append(num[i])
print (even)
print(odd)


##same but if u wanna count odd and even too 

num = [1,2,3,4,5,6,7,8,9,10]

even = []
odd= []

odd_count=0
even_count=0

for i in range (len(num)):
    if num [i] % 2 ==0:
        odd_count=odd_count+1
        even.append(num[i])
    else:
        even_count=even_count+1
        odd.append(num[i])
print (even)
print(odd)
print(even_count)
print(odd_count)
        
