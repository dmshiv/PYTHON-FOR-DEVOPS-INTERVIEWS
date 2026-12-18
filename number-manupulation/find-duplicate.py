numbers = [1, 2, 5, 6, 7, 3,3, 8]

for i in range (len(numbers)):
    for j in range (i+1 ,len(numbers)):
        if numbers[i]==numbers[j]:
            print (numbers[i])
            
##now how can print all just uniq values with out duplicate?

uniq = set(numbers)
print(uniq)
