
uid = "admin"
upass = "1234"

for i in range(3):
    userid=input("Enter your user id: ")
    userpass=input("Enter your password: ")
    
    
    if userid == uid and userpass == upass:
        print("succesful login")
        break
    else:
        print("Try again")

else:
    print("Your 3 attempts are over. Account blocked!")