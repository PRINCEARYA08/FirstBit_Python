no1=int(input("Enter first number: "))
no2=int(input("Enter second number: "))
print(no1//no2)

try:
    #Risky code
    print(no1//no2)

except ZeroDivisionError as z:
    print("I am from ZeroDivisionError block",z)
except Exception as e:
    print("Error is: ",e)
except:
    print("")