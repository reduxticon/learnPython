'''
first_name = "Antonio"
last_name = "Lay"
country = "Indonesia"
age = 950
is_married = True
skills = ['SQL', 'CSS_framework', 'PHP', 'Python', 'CodeIgniter']
person_info = {
    'firstname' : 'Antonio',
    'lastname' : 'Lay',
    'country' : 'Thailand',
    'city' : 'Bangkok'
}

print('Your first name is', first_name)
print('Your last name is', last_name)
print('Your info are', person_info)
print('Your info are', person_info)

print(type(person_info))
'''

#print(help(len))

'''Exercises: Level 1
Inside 30DaysOfPython create a folder called day_2. Inside this folder create a file named variables.py
Write a python comment saying 'Day 2: 30 Days of python programming'
Declare a first name variable and assign a value to it
Declare a last name variable and assign a value to it
Declare a full name variable and assign a value to it
Declare a country variable and assign a value to it
Declare a city variable and assign a value to it
Declare an age variable and assign a value to it
Declare a year variable and assign a value to it
Declare a variable is_married and assign a value to it
Declare a variable is_true and assign a value to it
Declare a variable is_light_on and assign a value to it
Declare multiple variable on one line
'''

#Day 2: 30 Days of Python programming
first_name = 'Leo'
last_name = 'Fibonacci'
full_name = (first_name, last_name)
country = 'Indonesia'
city = 'Pontianak'
age = 500
year = 2026
is_married = True
is_true = True
is_light_on = True
skills = ['welding', 'cooking', 'combat']
coding_skills = ['Python', 'PHP', 'SQL']
profile = {
    'strength' : 20,
    'dexterity' : 25,
    'intelligence' : 30,
    'luck' : 100
}

print(profile)




'''
Exercises: Level 2
Check the data type of all your variables using type() built-in function
Using the len() built-in function, find the length of your first name
Compare the length of your first name and your last name
Declare 5 as num_one and 4 as num_two
Add num_one and num_two and assign the value to a variable total
Subtract num_two from num_one and assign the value to a variable diff
Multiply num_two and num_one and assign the value to a variable product
Divide num_one by num_two and assign the value to a variable division
Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
Calculate num_one to the power of num_two and assign the value to a variable exp
Find floor division of num_one by num_two and assign the value to a variable floor_division
The radius of a circle is 30 meters.
Calculate the area of a circle and assign the value to a variable name of area_of_circle
Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
Take radius as user input and calculate the area.
Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords
'''

print(type(skills))
print(type(profile))
fname_len = len(first_name)
lname_len = len(last_name)
#print(fname_len - lname_len)
num_one = 5
num_two = 4
total = num_one+num_two
diff = num_one-num_two
product = num_one*num_two
division = num_one/num_two
remainder = num_two%num_one
exp = num_one**num_two
floor = num_one//num_two


import math
#Circle has radius of 30 meters
radius = 30

#Calculate area: pi * r^2
area_of_circle = math.pi * (radius**2)
print(f"Area of circle (radius 30m): {area_of_circle:.2f} square meters")

#Calculate circumference: 2 * pi * r
circum_of_circle = 2 * math.pi * radius
print(f"Circumference of circle (radius 30m): {circum_of_circle:.2f} meters")

#User input calculation
try:
    user_radius = float(input("Enter the radius of the circle: "))
    user_area = math.pi*(user_radius**2)
    print(f"The area of circle (radius 30m): {user_area:.2f} square meters")
except ValueError:
    print('Invalid input. Please enter a numeric value!')


#Help keyword
print(help(len))