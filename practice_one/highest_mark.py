n = int(input("Number of students: "))
mark = []

for _ in range(n):
    mark.append(float(input("Enter marks: ")))

    print("Highest Mark:", max(mark))
    