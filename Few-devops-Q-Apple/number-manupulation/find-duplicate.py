#find duplicate numbers 
num = [1, 2, 2, 5, 7, 3, 8, 5]

for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i] == num[j]:
            print (f" Duplicate numbers in list = {num[i]}  ")
        
