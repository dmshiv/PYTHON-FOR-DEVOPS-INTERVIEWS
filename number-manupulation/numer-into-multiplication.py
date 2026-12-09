numbers = [1, 2, 5, 6, 7, 3, 8]
target = 15

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] * numbers[j] == target:
            print(numbers[i], numbers[j])

#* 2 all num into 2

num = [1,2,3,4,5]

for i in range(len(num)):
    num[i] = num [i] * 2
print(num)    
     
   
#sqaure the same ?  
num = [1,2,3,4,5]

for i in range(len(num)):
    num[i] = num [i] ** 2
print(num)    
    
    