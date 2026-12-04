##dictionaries { }

# store key val 

x = {"name": "Narender", "age": 30}
print(x.values())

#dict_values(['Narender', 30])

##list all pairs with items ()

x = {"name": "Narender", "age": 30}
for index, ele in x.items():
    print(index ,ele)

    # name Narender
    #    age 30

#nested dictionary 
    
    x= { "   name      " :  " jack  "       ,      " age       "  :   "  89  " , "add" :    { "city":"hyd"            }       }
    print(x["add"]["city"])
