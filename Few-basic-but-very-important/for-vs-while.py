#count total characters length
text = "u r goddam right"

c = 0
for x in text:
  c = c+1 
print (c)

#now skip spaces with continue and get charcter length
text = "u r goddam right"

c = 0
for x in text:

    if x == " ":
        continue ##skip it
    c = c+1 
print (c)

#lets stop at first space 

text = "u r goddam right"

c = 0
for x in text:
    if x == " ":
        break
    c = c+1 
print (c)

#print first sentense 
text = "u r goddam. right"

c = 0
for x in text:

    if x == ".":
        break
    if x == " ":
        continue
    c = c+1 
print (c)



##while 
#count character length
text = "u r goddam right"

c = 0
x =0  ##index
while x < len(text):
  c = c+1 
  x=x+1
print (c)

#same but skip spaces
text = "u r goddam right"

c = 0
x = 0

while x < len(text):

    if text[x] == " ":
        x = x + 1  ##increase index by 1 and find " " when found just skip it 
        continue

    c = c + 1
    x = x + 1  ##regular indexing 

print(c)

##stop at first sentance .

text = "u r goddam. right"
c = 0
x = 0

while x < len(text):

    if text[x] == ".":
        x = x + 1
        break     ##found . stop there 
        
    if text[x] == " ":
        x = x + 1
        continue     ##rest plz skip it 
        
    c = c + 1
    x = x + 1

print(c)

