##Tuples  (  )

x = ("1" , "2" ,"3" , "4")

print(x)

#lests add new num to tuple yes 1 2 3 remain same cant change ofcour u can add new 
#yes tuple can have duplicate values lile 1 ,2 ,2 ..etc its solid u cant change it only add new .***

x= (1,2,3)
new = x+(4,)
print(x)
print (new)

# (1, 2, 3)  # original 
# (1, 2, 3, 4) ##complete new 


Python Collections: List vs Tuple vs Set
Feature	List	Tuple	Set
Maintains order?	Yes	Yes	No guaranteed order
Allows duplicates?	Yes	Yes	No
Can be modified?	Yes	No	Yes
Indexing allowed?	Yes	Yes	No
Syntax	[]	()	{}
1. List
	• Ordered collection.
	• Allows duplicate elements.
	• Mutable (can be modified).
	• Supports indexing.
	• Syntax: []
Example:
fruits = ["apple", "banana", "cherry", "apple"]
2. Tuple
	• Ordered collection.
	• Allows duplicate elements.
	• Immutable (cannot be modified after creation).
	• Supports indexing.
	• Syntax: ()
Example:
fruits = ("apple", "banana", "cherry", "apple")
3. Set
	• Unordered collection (no guaranteed insertion order).
	• Does not allow duplicate elements.
	• Mutable (elements can be added or removed).
	• Does not support indexing.
	• Syntax: {}
Example:
fruits = {"apple", "banana", "cherry"}
Important Python Functions
	• list() – Converts an iterable into a list.
	• tuple() – Converts an iterable into a tuple.
	• set() – Converts an iterable into a set and removes duplicates.
	• sorted() – Returns a new sorted list.
Quick Memory Trick
	• List: Ordered + Mutable + Duplicates allowed.
	• Tuple: Ordered + Immutable + Duplicates allowed.
	• Set: Unordered + Mutable + No duplicates.



