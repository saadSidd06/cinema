"""
This is Part 1: Grand Welcome of the Lab 1 Assignment
Takes in three inputs and interprets them
Author: Saad Siddiqui
When: September 25, 2025
"""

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
print("Welcome " + name + "!")
genre = input("Enter your favorite genre: ")

# Determine code
code = ""
code = code + new_spice[0] + new_spice[1]
code = code + name[len(name) - 1]
code = code + genre[0] + genre[1]
code = code.upper()
print("Here's your special code for your next visit '" + code + "'")