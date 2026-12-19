#set {     }  uniq elements ,ordering also NO***

#remove duplicates from a list ? how via set ( )

x=[1,1,2,3,4,5]
uniq = set(x)
print(uniq)

#o/p : {1, 2, 3, 4, 5}  ##thats set 

#can set remove duplicate val form tuple ? yes 

x=(1,1,2,3,4,5) # () thats tuple 
uniq = set(x)
print(uniq)

#o/p = {1, 2, 3, 4, 5}  ###set

#combine sets with union ?

x = {1, 2, 3}
y= {3, 4, 5}

x.update(y)
print(x)

#o/p = {1, 2, 3, 4, 5}

# - Lists → extend()
# - Sets → update()



#find common items with intersection 

x = {1, 2, 3}
y= {3, 2, 5}

common = (set (x) & set (y))

print(common)


#o/p #{2, 3}


