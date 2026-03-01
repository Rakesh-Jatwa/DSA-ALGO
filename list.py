marks = [90, 80, 70, 60, 50]
print("Marks List:", marks)

i = 0
while i < len(marks):
    marks[i] += 5  # Adding grace marks
    i += 1
print("Updated Marks List:", marks)


students = ["Alice", "Bob", "Charlie"]

i = 0

for student in students:
    if student == "Bob":
        continue
    print(student)
    
