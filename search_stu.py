students={}
n=int(input("Enter no of students:"))
for i in range(n):
    name=input("Enter Student Name:")
    marks=int(input("Enter Marks:"))
    students[name]=marks
search=input("Enter student name to find:")
if search in students:
    print("Marks:",students[search])
else:
    print("Student not found")
