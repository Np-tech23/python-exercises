##while loop 1

# name = input("Enter your name: ")

# while name == "":
#     print("You didn't enter your name. Please try again.")
#     name = input("Enter your name: ")
    
# print(f"Hello, {name}!")    


##while loop 2

# age = int(input("Enter your age: "))

# while age < 0:
#     print("Age cannot be negative. Please try again.")
#     age = int(input("Enter your age: "))

# print(f"You are {age} years old.")

##while loop 3

# num = int(input("Enter a number between 1 to 36: "))

# while num<1 or num>36:
#     print("Invalid input. Try again.")
#     num = int(input("Enter a number between 1 to 36: "))

# print(f"You chose {num}.")

##while loop 4

fav_song = input("Enter your favourite song or press 'E' to exit: ")

while fav_song != "E":
    print(f"Your favourite song is {fav_song}.")
    fav_song = input("Enter another song you like or press 'E' to exit: ")

print("Thank you for sharing your favourite songs!")