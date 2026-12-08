print("Welcome to the Interactive Personal Data Collector")

name = str(input("Please enter your name: "))
age = int(input("Please enter your age: "))
height = float(input("Please enter your height in meters: "))
favourite = int(input("Please enter your favourite number: "))

print("Thank you! Here is the information we collected: ")


print("Name:", name,"(Type:", type(name),"Memory address:", id(name),")")
print("Age:", age,"(Type:", type(age),"Memory address:", id(age),")")
print("Height:", height,"(Type:", type(height),"Memory address:", id(height),")")
print("Favourite number:", favourite,"(Type:", type(favourite),"Memory address:", id(favourite),")") 

print("Your birth year is ", 2026 - age, "(based on your age of 25)")

print("Thank you for using the Personal Data Collector. Goodbye!")