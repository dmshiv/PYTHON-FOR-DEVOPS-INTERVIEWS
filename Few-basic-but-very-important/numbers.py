#Reverse numbers *** asked in VISA int


#Find a num in list 

x = [1,2,3,4]
if 4 in x:
    print("yes")
else:
    print("no")

#print numbers in reverse order with for

for number in range(10, 0, -1):
    print(number)


#out 10…1  # -1 each time

for num in range (1,100):
 print(num)

#prints 1…99

for num in range (100):
 print(num)

#prints 0…99


##hop counts

for num in range (0,11,2):
 print(num)

##prints 2 ,4….10

#Same 1...100 and 100....1 but in while

c = 0
while c < 100:
  print (c)
  c = c+1

#prints 1…100

c = 100
while c > 0:
  print (c)
  c = c-1

#prints 100…1   ##reverse 

#Break

for num in range (1, 10):
    if num == 6:
     break
    print (num)   

    
#1…..5 


#Continue

for num in range (1, 11):
    if num % 2 == 0:
      continue
    print (num)   

#what contunue does id removes 2,4,6...and prints remaning 1,3,5...

#Pass

for i in range (1,11):
    if i % 2 ==0:
        pass
        
    print(i)

#out = 1......10 pass doesnt execute anything 

##**print even and odd numbers 

for i in range (1,11):
    if i % 2 ==0:
        print(i)
#out : 2,4,.....

##odd? use continue 

for i in range(1, 101):
    if i % 2 == 0:
        continue
    print(i)
#out: continue captures remainders with 0 thats 2,4,6.....
#and removes them and prints remianing which r 1 3,5 ....odds  




