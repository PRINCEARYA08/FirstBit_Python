from userdef import Ageerror
try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise Ageerror("Age cannot be negative.")
    elif age < 18:
        raise Ageerror("bhai tu abhi chota hai, tu vote nhi de sakta...")
    else:
        print("hn bhai tu vote de sakta hai...")
except Exception as e:
    print(e)
except Ageerror as ae:
    print(ae)