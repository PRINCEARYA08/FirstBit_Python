class Main:
    def showMenu(self):
        while True:
            print("1. Add Employee")
            print("2. Display Employee")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Exit")
            cho = int(input("Enter your choice: "))
            if cho == 1:
                print("I am in Add Employee")
            elif cho == 2:
                print("I am in Display Employee")
            elif cho == 3:
                print("I am in Search Employee")
            elif cho == 4:
                print("I am in Update Employee")
            elif cho == 5:
                print("I am in Delete Employee")
            elif cho == 6:
                print("I am in Exit")
                break
            else :
                print("Invalid choice. Please try again.")
                
                
m=Main()
m.showMenu()
            