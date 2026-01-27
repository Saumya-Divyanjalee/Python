marks = []

while True:
    m = int(input("Enter marks (-1 to stop): "))

    if m == -1:
        break

    marks.append(m)

print("Average:", sum(marks) / len(marks))
