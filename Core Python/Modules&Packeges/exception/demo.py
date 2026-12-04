# no1=int(input("Enter first number: "))
# no2=int(input("Enter the Number 2 "))
# if no2!=0:
#     print(no1//no2)
# else:
#     print("Bhia tu zero se divide kar raha hai... ")
# print("I am good... ")
try:
    # Risky Code4
    no1=int(input("Enter the Number 1 "))
    no2=int(input("Enter the Number 2 "))
    print(no1//no2)
except ZeroDivisionError as z:
    print("I am from Zero div ",z)
except ValueError as e:
    print("Print i am in ValueErr as ",e)
except Exception as e:
    print("Print i am in eXception as ",e)
else:
    print("Their is no Exception... ")