#print combination of nums that r > 10
num = [1, 2, 5, 6, 7, 3, 8]

tar = 10

for i in range (len(num)):
    for j in range(i+1,len(num)):
        if num[i]+num[j] > tar:
            print(f" {num[i]} + {num[j]} ={num[i] +num[j]}  ")
#out
#6+8=14

##how about less than ? print combination of num that < 5
num = [1, 2, 5, 6, 7, 3, 8]

tar = 5

for i in range (len(num)):
    for j in range(i+1,len(num)):
        if num[i]+num[j] < tar:
            print(f" {num[i]} + {num[j]} ={num[i] +num[j]}  ")
#out
#1+2= 3

