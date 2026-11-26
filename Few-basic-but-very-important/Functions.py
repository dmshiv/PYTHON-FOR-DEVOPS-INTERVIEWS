
#call a fucntion 
def hey():
    print("sham")
hey()    

#call a fuc multiple times 
def hey():
    print("sham")
hey()    
hey()
hey()

#paranthesis insert a word*******VVVV

def person(name):
    print( "hello" + name    )
person("shiva")    

#will use multiple parameters 

def person(name , age ):
    print( "hello" + str(age)   )
person("shiva" , 30)    
    
#return
def add_numbers(a, b):
    return a + b

total = add_numbers(3, 4)
print(total)

doubled_total = total * 2
print(doubled_total)

##return default value 

def greet_default(name="friend"):
    print("Hello, " + name + "!")

greet_default()

##taking all numbers arguments are nothing but  single star *

#double star we call ** as kwargs 

def add_all_num(*num):
    return sum(num)
print(add_all_num(1,2,3))

##variable inside a fucntion can only be used inside not outside 

def name():
    person = "shamm"
    print(person)
name()    

#yes a fucntion can use vaiable form outside

person = "shamm"
def name():
    
    print(person)
name()    

#******vvvvvvvv lamda 
#lamda is a built in fuction 
sqaure = lambda x:x*x
print(sqaure(10))

#lamda with 2 inputs 

multi = lambda a,b : a*b
print(multi(10,100))

##there is a list 1 ,2 ,3, 4 sqaure them all by lambda ?
Square = lambda x:x*x
num = [1,2,3,4]
Squaring_num = list(map(sqaure ,num))
print (Squaring_num)

#print only even numbers 

num = [1,2,3,4,5,6,7,8,9,10]

even_num = list(filter(lambda x : x % 2 == 0 ,num ))
print (even_num)


#only only old num

numbers = [1, 2, 3, 4, 5, 6]

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

print(odd_numbers)

##ok now find odd and sqaure them 

numbers = [1, 2, 3, 4, 5, 6]

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

print(odd_numbers)

sqauing_odd = [ x**2 for x in odd_numbers     ]
print (sqauing_odd)
