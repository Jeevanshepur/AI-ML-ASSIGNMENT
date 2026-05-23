students = []

for i in range(5):
    print("\nEnter details for student", i+1)
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    
    student = {
        "name": name,
        "marks": marks
    }
    
    students.append(student)

topper = students[0]
for s in students:
    if s["marks"] > topper["marks"]:
        topper = s

total = 0
for s in students:
    total += s["marks"]

average = total / len(students)

print("\n--- Student Grades ---")
for s in students:
    if s["marks"] >= 90:
        grade = "A"
    elif s["marks"] >= 75:
        grade = "B"
    elif s["marks"] >= 50:
        grade = "C"
    else:
        grade = "F"
    
    print(s["name"], "Marks:", s["marks"], "Grade:", grade)

print("\n--- Results ---")
print("Topper:", topper["name"], "with", topper["marks"], "marks")
print("Class Average:", average)