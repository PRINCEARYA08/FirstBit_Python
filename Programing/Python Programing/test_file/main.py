while True:
    print("Program is start here...")
    print("add book 1:")
    print("delete book 2:")
    print("display book 3:")
    print("exit 4:")
    
    choice = input("Enter your choice: ")

    if choice == '1':
        print("You have chosen to add a book.")
    elif choice == '2':
        print("You have chosen to delete a book.")
    elif choice == '3':
        print("You have chosen to display books.")
    elif choice == '4':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")