try:
    num = int(input("Enter number: "))
    print(10 / num)

#user type hello and press enter
#u will get ValueError
#because hello is not a number

#since u found value error dont crash 
#just print message

except ValueError:
    print("You entered text instead of number")


##if u find this error zero division print this message

# except means except this leave it even if error dont crash 
except ZeroDivisionError:
    print("Cannot divide by zero")