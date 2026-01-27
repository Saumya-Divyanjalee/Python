# if condition:
#     # code runs if condition is true
# elif another_condition:
#     # code runs if above condition is false and this is true
# else:
#     # code runs if all conditions are false



num = int(input('Enter a number: '))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# if , elif, and else are used for decision making in Python.The if statement checks the first condition, elif checks additional conditions, and else executes when all conditions are false.