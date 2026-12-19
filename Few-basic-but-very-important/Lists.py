
###python condisers " 1" or '1' both as same no diff ur wish u can use any 


#print list 
x = ["1" , "2"]
print(x)

#length
x = ["1" , "2"]
print(len(x))

#index
x = ["1" , "2"]
print(x[0])

#negative indexing 

x = ["1" , "2"]
print(x[-1])

#slicing 

x = ["1" , "2" , "3" , "4"]
print(x[0:2])

#append only one item 

x = ["1" , "2"]

x.append("3")
print(x)

#wanna add 2 lists ?

x = ["1" , "2"]
y = ["3" , "4"]

x.extend(y)

print(x)

#add item to a specific position where 100 goes at 2 and remaiing move at head

x = ["1" , "2" ,"3" , "4"]
x.insert(2, "100")
print(x)

#remove last item 

x = ["1" , "2" ,"3" , "4"]
removing_last_item = x.pop()
print(x) ##prints remianing 
print (removing_last_item) #what got removed 

#remove a item with its value itlself 

x = ["1" , "2" ,"3" , "4"]
x.remove("1")
print(x)

#put list in a order with sort 

x = ["1" , "4" ,"3" , "2"]
x.sort()
print(x)

#what list did u sorted ?

x = ["1" , "4" ,"3" , "2"]

print(sorted(x))
print(x)

##reverse a list 

x = ["1" , "2" ,"3" , "4"]
x.reverse()
print(x)

##list comprehension with string WITH " "

num = ["1","2","3"]

for i in range (len(num)):
    num[i] = num[i] * 2
    print(num[i])

# o/p "1" *2 = 11 / "2" * 2 = 22 why ? " " is a string 

#   1   * 2 = 2 why ? cause interger 


## lets mutiply our iist with *2 how ?**********VVVVV
num = [1,2,3]

for i in range (len(num)):
    num[i] = num[i] * 2
    print(num[i])

##print items with postions? ##########VVVVV

num = [1,2,3]

for i in range (len(num)):
    num[i] = num[i] *2
    print(i,num[i])
    
    #  i = 0 => at 0 we have num =1 ...num[0] => 1 ...1^2  so it becomes 0 ,1
    #  i = 1 =>at 1 we have num=2......num[1] => 2....2^2  so it becomes 0 ,4
        

 #paring up 2 lists 

score = [90,23,35]

students = ["ram","sham","kam"]

for i in range (len(score)):
    print(score[i] , students[i])










