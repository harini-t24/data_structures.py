students = []

n = int(input("Enter number of students: "))

for i in range(n):
    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))
    students.append((sid, name, marks))

students = tuple(students)

print("\nAll Student Details")
for s in students:
    print(s)

# Search student by ID
sid = int(input("\nEnter ID to search: "))
for s in students:
    if s[0] == sid:
        print("Student Found:", s)

# Find highest marks without lambda
max_marks = students[0][2]
highest_student = students[0]

for s in students:
    if s[2] > max_marks:
        max_marks = s[2]
        highest_student = s

print("Highest Marks:", highest_student)

# Students with marks < 40
print("Students with marks < 40")
for s in students:
    if s[2] < 40:
        print(s)

# Average marks
total = 0
for s in students:
    total = total + s[2]

avg = total / len(students)
print("Average Marks:", avg)
