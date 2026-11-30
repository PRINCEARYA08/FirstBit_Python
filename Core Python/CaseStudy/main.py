from empmanage import EmpManage
class Main:
    def login():
        uid=input("Enter your user id: ")
        password=input("Enter your password: ")
        if uid=="admin" and password=="1234":
            
            m=Main()
            m.showMenu()    
            # print("Login successful")
        else:
            print("Invalid user id or password")
            
    def showMenu(self):
        
        while True:
            print("1. Add Employee")
            print("2. Display Employee")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Exit")
            
            em=EmpManage()  # object creation of EmpManage class
            
            cho = int(input("Enter your choice: "))
            if cho == 1:
                em.addEmp()
            elif cho == 2:
                em.displayEmp()
            elif cho == 3:
                em.searchEmp()
            elif cho == 4:
                em.updateEmp()
            elif cho == 5:
                em.deleteEmp()
            elif cho == 6:
                print("I am in Exit")
                break
            else :
                print("Invalid choice. Please try again.")
                
                
Main.login()