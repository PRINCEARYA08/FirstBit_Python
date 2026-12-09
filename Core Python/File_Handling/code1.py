class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Roll={self.roll}\tName={self.name}\tMarks={self.marks}")

    def __str__(self):
        return f"{self.roll}\t{self.name}\t{self.marks}"


students = [
    Student(201, "Aarav", 88),
    Student(602, "Neha", 92),
    Student(203, "Kabir", 79)
]

# Writing list of objects to a text file
with open("students.txt", "w") as f:
    for s in students:
        f.write(str(s) + "\n")

print("Data add successfully.")

# Reading back from the text file
with open("students.txt", "r") as f:
    print("\nreading from file:")
    print(f.read())