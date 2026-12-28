name = "Naina"
age = 21
cgpa = 8.2
is_student = True

age = float(age)
cgpa = int(cgpa)

print(age)
print(cgpa)

print(type(name))
print(type(age))
print(type(cgpa))
print(type(is_student))

name = input("Enter your name: ")
age = int(input("Enter your age: "))
cgpa = float(input("Enter your CGPA: "))
is_student = input("Are you a student? (yes/no): ") == "yes"
is_birthday = input("Is it your birthday today? (yes/no): ") == "yes"

# input is always taken in string format so we need to convert it into 
# int afterwards to perform mathematical operations.
age = int(age)
cgpa = float(cgpa)

print(f"Hello, I am {name}!")
print(f"I'm {age} years old.")
print(f"My CGPA is {cgpa}")

if is_student:
    print("I am a student.")
else:
    print("I am not a student.")
    

if is_birthday:
    age += 1
    print("Happy Birthday! You are now", age, "years old. Have a great birthday!")
else:
    print("Have a great day!")
