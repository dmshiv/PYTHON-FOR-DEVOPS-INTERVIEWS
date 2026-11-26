#set {     }  uniq elements ,ordering also NO***

#remove duplicates from a list ? how via set ( )

x = [  1,1,4,4,5    ] #list 
uniq = set(x)
print(sorted(uniq))

#[1, 4, 5]
#for integers dont use " " or '   '.......ok 

#can set remove duplicate val form tuple ? yes 

x = ( 1,1,4,4,5   )#tuple
uniq = set(x)
print(sorted(uniq))

#combine sets with union ?

x = {1, 2, 3}
y= {3, 4, 5}

print(sorted(x|y))

#find common items with intersection 

x = {1, 2, 3}
y= {3, 4, 5}

print(sorted(x  & y))


##QQQ

names = ["Narender", "Asha", "Ravi"]
countries = ["India", "USA", "India"]

# Build a list of dictionaries by pairing names with countries
records = [{"name": name, "country": country} for name, country in zip(names, countries)]

# records = [
#     {"name": "Narender", "country": "India"},
#     {"name": "Asha", "country": "USA"},
#     {"name": "Ravi", "country": "India"}
# ]




# Pull the country out of every record, then find the unique ones
countries_in_records = [item ["country"] for item in records]

#"Go inside this dictionary and give me the value associated with the key country."

unique_countries = sorted(set(countries_in_records))

# Print each record with its position number
for index, record in enumerate(records):
    print(index, record)

print("Unique countries:", unique_countries)
# 0 {'name': 'Narender', 'country': 'India'}
# 1 {'name': 'Asha', 'country': 'USA'}
# 2 {'name': 'Ravi', 'country': 'India'}
# Unique countries: ['India', 'USA']

