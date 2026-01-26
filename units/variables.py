#1.Creating a Variable (Basic)

x = 10
print(x)

#2.Variable with Different Data Types

age = 25            #int
price = 100.05      #float
name = "Saumya"     #str
in_active = True    #bool

print(age)
print(price)
print(name)
print(in_active)


#3.Checking Variable Type

x = 100
print(type(x))  #<class 'int'>

x = 99.9
print(type(x))  #<class 'float'>

x = 'saumya'
print(type(x))  #<class 'str'>

x = False
print(type(x))  #<class 'bool'>


#4.Reassigning a Variable

y = 20
print(y)

y = 100
print(y)

#5.Multiple Variable Assignment

a,b,c = 1,2,3
print(a,b,c)

#6.Same Value to Multiple Variables

x = y = z = 100
print(x,y,z)

#7.Swapping Variables

a = 10
b = 20

a,b = b,a
print(a)
print(b)

#8.Variable Memory Address (id())

x = 10
a = 10
y = 20

print(id(x)) #Same memory address
print(id(a)) #Same memory address
print(id(y))

#9.Variable Depends on Another Variable
x = 5
y = x

print(y)

#10.Using Variables in Calculations

a = 10
b = 3

sum = a + b
multi = a * b
div = a / b

print(sum)
print(multi)
print(div)

#11.Variables Input from User

name = input("What is your name?")
age = input("What is your age?")

print("Name:", name)
print("Age:", age)


#12.Change Variable Type (Type Casting)

x = "100"
print(type(x))

x = int(x)
print(type(x))

