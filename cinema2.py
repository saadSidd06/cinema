"""
This is Part 2: Curated Movie List of the Lab 1 Assignment
Calculates balance from inputs and reccomends movies
Author: Saad Siddiqui
When: September 25, 2025
"""

# Define movies (as genre lists) for use later
action = "John Wick 7 Top Gun 5"
comedy = "Dictator 6 Night School 5"
scifi = "Inception 8 Avatar 5"
history = "Oppenheimer 10 The Imitation Game 5"

name = input("Enter your name: ")
spice = input("Enter your favorte spice: ")
print("")

# Capitalize all first letters of spice, and store the welcome message
list_spice = spice.split()
new_spice = ""
for n in range(len(list_spice)):
    list_spice[n] = list_spice[n].capitalize()
    new_spice = new_spice + list_spice[n] + " "
welcome = "Welcome to " + new_spice + "Cinema"

# Create border decoration around intro
def border_decoration():
    decoration = ""
    for n in range(len(welcome)):
        decoration = decoration + "*"
    print(decoration)

border_decoration()
print(welcome)
border_decoration()
print("Hello " + name + "!")
genre = input("Enter your favorite genre: ").lower()

# Determine code
code = ""
code = code + new_spice[0] + new_spice[1]
code = code + name[len(name) - 1]
code = code + genre[0] + genre[1]
code = code.upper()
print("Here's your special code for your next visit '" + code + "'")

# Calculate movie balance
print("")
balance = (((len(new_spice) - 1) + len(genre)) / 2) + (len(name) % 2) # subtract one because we added a space to the end of the string in previous code
print('Your movie balance: $' + str('{:.2f}'.format(balance)) + '.') # Rounded to two decimals according to monetary conventions
print("")

# Recommend movies based on genre
print("Available Movies: ")
if genre == "action":
    print("John Wick - $7\nTop Gun - $5")
elif genre == "comedy":
    print("Dictator - $6\nNight School - $5")
elif genre == "scifi":
    print("Inception - $8\nAvatar - $5")
elif genre == "history":
    print("Oppenheimer - $10\nThe Imitation Game - $5")
else: #genre not found
    print("There are no available movies for " + genre + ".")