total_percentage = 0
n = int(input("Enter number of students: "))


for i in range(1,n+1):
    total_number=0
    print(f"Enter Student {i} marks")
    for j in range(1,6):
        marks=int(input(f"Enter mark of subject {j}:"))
        total_number=total_number+marks
    persentage=1
    percentage=(total_number / 500)*100
    
    print("Student", i,"total marks is",total_number, "and Percentage:", percentage, "%")

    total_percentage = total_percentage + percentage
print("Average Percentage of all students:", total_percentage/n, "%")