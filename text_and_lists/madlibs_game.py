##E_3- madlibs game

print("Welcome to the Madlibs game!")

name = input("Enter a name: ")
object = input("Enter an object: ")
dirty_word = input("Enter a dirty word: ")
favourite_food = input("Enter your favourite food: ")

story = "{name} is red, {object} are blue, you are my {dirty_word}, and I love {favourite_food}!"

print(story.format(name=name, object=object, dirty_word=dirty_word, favourite_food=favourite_food))