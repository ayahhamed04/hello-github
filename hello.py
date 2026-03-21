print("Hello, World!")
print("Welcome to Python programming!")
# project: hello github
# purpose: learning python basics and practising with github
#---SECTION 1: VARIABLES AND DATA TYPES---
my_name = "Ayah"
my_age = 22
learning_python = True
# ---SECTION 2: F-STRINGS---
greeting = f"Hi, I'm {my_name}!"
about_me = f"I'm {my_age} years old and I'm learning Python: {learning_python}."
print(f"My name is {my_name}, I am {my_age} years old, and it is {learning_python} that I am learning Python.")
#---SECTION 3: PRINT---
print(greeting)
print(about_me)
#---SECTION 4: MATHS---
years_until_30 = 30 - my_age
print(f"I will be 30 in {years_until_30} years.")
#---SECTION 5: IF/ELSE---
if learning_python == True:
    print(f"{my_name} is currently learning Python.")
else:
    print(f"{my_name} is not currently learning Python.")
    
