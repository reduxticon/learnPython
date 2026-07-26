##########################################
#####################CONDITIONALS#####################
##########################################

#####################if#####################
a = 5
if a > 0:
    print(f'{a} is a positive number')

#####################if else#####################
# syntax
# if condition:
#     this part of code runs for truthy conditions
# else:
#      this part of code runs for false conditions

a = -5
if a > 0:
    print(f'{a} is a positive number')
else:
    print(f'{a} is not a positive number')

#####################if elif else#####################
# syntax
# if condition:
#     code
# elif condition:
#     code
# else:
#     code

a = 0
if a > 0:
    print(f'{a} is a positive number')
elif a < 0:
    print(f'{a} is not a positive number')
else:
    print(f'{a} is a zero')

#####################shorthand#####################
# syntax
# code if condition else code
a = 5
print(f'{a} is positive') if a > 0 else print(f'{a} is negative')

#####################nested if#####################
# syntax
# if condition:
#     code
#     if condition:
#     code

a = 3
if a > 0:
    if a % 2 == 0:
        print(f'{a} is a positive and even number')
    else:
        print(f'{a} is a positive and odd number')
elif a == 0:
    print(f'{a} is zero')
else:
    print(f'{a} is negative')

#####################If with AND logical operator#####################
# this is used to avoid nested if
# syntax
# if condition and condition:
#     code

a = -3
if a > 0 and a % 2 == 0:
    print(f'{a} is a positive even number')
elif a > 0 and a % 2 != 0:
    print(f'{a} is a positive odd number')
elif a < 0 and a % 2 == 0:
    print(f'{a} is a negative even number')
elif a < 0 and a % 2 != 0:
    print(f'{a} is a negative odd number')
else:
    print(f'{a} is zero')

#####################if with OR logical operator#####################
# syntax
# if condition or condition:
#     code

user = 'Antonio'
access_level = 2
if user == 'admin' or access_level >= 4:
    print('Access granted!')
else:
    print('Access denied!')

print()
print()

#####################EXERCISE#####################

###Exercises: Level 1
'''
1. Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years. Output:
    ```sh
    Enter your age: 30
    You are old enough to learn to drive.
    Output:
    Enter your age: 15
    You need 3 more years to learn to drive.
    ```

2. Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age. Output:
    ```sh
    Enter your age: 30
    You are 5 years older than me.
    ```

3. Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. Output:
    ```sh
    Enter number one: 4
    Enter number two: 3
    4 is greater than 3
    ```
'''

### Exercises: Level 2
'''
   1. Write a code which gives grade to students according to theirs scores:
    ```sh
    90-100, A
    80-89, B
    70-79, C
    60-69, D
    0-59, F
    ```

   2. Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is:
    September, October or November, the season is Autumn.
    December, January or February, the season is Winter.
    March, April or May, the season is Spring
    June, July or August, the season is Summer
   3. The following list contains some fruits:

    ```sh
    fruits = ['banana', 'orange', 'mango', 'lemon']
    ```

    If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')
'''

### Exercises: Level 3
'''
   1. Here we have a person dictionary. Feel free to modify it!
    ```py
            person={
        'first_name': 'Asabeneh',
        'last_name': 'Yetayeh',
        'age': 250,
        'country': 'Finland',
        'is_married': True,
        'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
        'address': {
            'street': 'Space street',
            'zipcode': '02210'
        }
        }
    ```

     * Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
     * Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
     * If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
     * If the person is married and if he lives in Finland, print the information in the following format:

```py
    Asabeneh Yetayeh lives in Finland. He is married.
```
'''

# Answer
# lvl1.1
def ageVerification():
    userAge = int(input('Enter your age: '))
    if userAge >= 18:
        print('You are elligible to learn driving')
    else:
        print(f'You are NOT! elligible to learn driving. \n Wait for {18-userAge} years!')
    
# ageVerification()

#lvl1.2
def ageComparison():
    print('Who is older? Me or you?')
    myAge = int(input('My age is: '))
    yourAge = int(input('Your age is: '))
    if myAge > yourAge:
        if myAge - yourAge < 2:
            print(f'I am {myAge-yourAge} year older than you')
        else:
            print(f'I am {myAge-yourAge} years older than you')
    elif myAge == yourAge:
        print('We are at the same age!')
    else:
        if yourAge-myAge < 2:
            print(f'You are {yourAge-myAge} year older than me')
        else:
            print(f'You are {yourAge-myAge} years older than me')

# ageComparison()

#lvl1.3
def twoNumber():
    a = int(input('Enter number one: '))
    b = int(input('Enter number two: '))
    if a > b:
        print(f'{a} is greater than {b}')
    elif a < b:
        print(f'{b} is greater than {a}')
    else:
        print(f'{a} and {b} is equal')

# twoNumber()

#lvl2.1
def scoring():
    score = int(input('Your score is: '))
    if score >= 90:
        print('A')
    elif score >= 80:
        print('B')
    elif score >= 70:
        print('C')
    elif score >= 60:
        print('D')
    else:
        print('F')

# scoring()

#lvl2.2
#not using module yet. Let's practice with dictionary
monthMap = {
    1:'January',
    2:'February',
    3:'March',
    4:'April',
    5:'May',
    6:'June',
    7:'July',
    8:'August',
    9:'September',
    10:'October',
    11:'November',
    12:'December'
}
# print(monthMap.get(2)) okay that works
def userMonth(x):
    try:
        month_num = int(input("Enter a month number (1-12): "))
        if month_num in x:
            print(f'Your choice of month is {x.get(month_num)}')
            #using grouping with simple in (membership)
            if month_num in (9, 10, 11):
                print('Winter')
            elif month_num in (12, 1, 2):
                print('Spring')
            elif month_num in (3, 4, 5):
                print('Summer')
            elif month_num in (6, 7, 8):
                print('Autumn')
        else:
            print('Invalid month number!')

    except ValueError:
        print('Error: Invalid input!')
            
# userMonth(monthMap)

#lvl2.3
fruits = ['banana', 'orange', 'mango', 'lemon']

def checkOrAdd():
    print("; \n".join(fruits))
    try:
        userFruit = str(input("Enter fruit: "))
        if userFruit in fruits:
            print(f'{userFruit} already exist!')
        else:
            fruits.append(userFruit)
            print(f'New fruit list: \n {', '.join(fruits)}')
    except ValueError:
        print('Error: Invalid input!')

# checkOrAdd()

#lvl3.1
person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
skillList = person.get('skills')

if len(person.get('skills')) > 0:
    print(f'The middle skill is {skillList[len(skillList)//2]}')
    if 'Python' in skillList:
        print("Python is included")

if all(skill in skillList for skill in ['React', 'Node', 'MongoDB']):
    print('He is a fullstack developer')
elif all(skill in skillList for skill in ['Node', 'Python', 'MongoDB']):
    print('He is a back-end developer')
elif all(skill in skillList for skill in ['React', 'JavaScript']):
    print('He is a front-end developer')
else:
    print('Unknown title!')

if person.get('is_married') == True and person.get('country') == 'Finland':
    print('Asabeneh Yetayeh lives in Finland. He is married.')