##print total length

# x = "hddishjdihjwdhwjhdjwidhebhdheidheehd"

# print(len(x))

# 36

##find exactletter via index 

# x = "hddishjdihjwdhwjhdjwidhebhdheidheehd"

# print(x[3])

# i 

##Counting from the End with Negative Indexing

# x = "hddishjdihjwdhwjhdjwidhebhdheidheehd"

# print(x[-1])

# o/p = d

##slicing get first 3 letters

# x = "hddishjdihjwdhwjhdjwidhebhdheidheehd"

# print(x[0:3])

# hdd

##step size printing 

# x = "python"

# print(x[0:6:2])

# pto

##make upper and lower case 

# x = "Heisenberg"
# print(x.upper())
# print(x.lower())

##remove extra spaces with strip 

# x = "      showa       "
# print (x.strip())

# o/p showa

##use find text at which index 

# x = "I"
# print(x.find("I"))

# o/p = 0

##replace word with another ?

# x = " i have"

# print(x.replace("have"   , "want"))

#o/p = i want

##join 2 strings with concatenation 

# x = "iam"
# y = "shiv"

# print( x +" "+ y)

# o/p = iam shiv

## F string 

# x = "walter"
# y = "white" 

# print (f" {x} {y} is a devil")

##spliyt a sentense 

# x = "iam not in danger skyler"

# print(x.split())

# o/p = ['iam', 'not', 'in', 'danger', 'skyler']

##now can u make ['iam', 'not', 'in', 'danger', 'skyler'] to iam not in danger skyler ?
x = ["iam", "not", "in", "danger", "skyler"]

print(" ".join(x))
