marks = []

for i in range(5):
    marks.append(float(input(f"Subject {i+1} marks: ")))

total = sum(marks)
avg = total / 5

if avg >= 75:
    grade = "A"
elif avg >= 60:
    grade = "B"
elif avg >= 50:
    grade = "C"
else:
    grade = "Fail"

print("Total:", total, "Average:", avg, "Grade:", grade)

# In Python, append() is a method used with lists to add a new element at the end of the list. For example, if I have a list marks = [] and I do marks.append(80), the number 80 will be added to the list. I can keep appending values, and they will all be stored in the order they were added.
print("Marks:", marks)
