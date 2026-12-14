
students = [
    {"name": "Amit", "marks": 75},
    {"name": "Rahul", "marks": 90},
    {"name": "Priya", "marks": 65},
    {"name": "Neha", "marks": 85}
]

try:
   
    for i in range(len(students)):
        for j in range(i + 1, len(students)):
            if students[i]["marks"] < students[j]["marks"]:
                students[i], students[j] = students[j], students[i]

    with open("students.txt", "w") as f:
        for s in students:
            f.write(s["name"] + " " + str(s["marks"]) + "\n")

    print("Data saved")

     
    with open("students.txt", "r") as f:
        print("\nStudent Records:")
        print(f.read())

except FileNotFoundError:
    print("File not found!")

except PermissionError:
    print("Permission denied!")

except Exception as e:
    print("Error:", e)
