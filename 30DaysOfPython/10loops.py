##########################################
#####################LOOPS#####################
##########################################

#####################while loop#####################
# We use the reserved word while to make a while loop. 
# It is used to execute a block of statements repeatedly until a given condition is satisfied. 
# When the condition becomes false, the lines of code after the loop will be continued to be executed.

# syntax
# while condition:
#     code goes here

'''
count = 0
while count < 5:
    print(count)
    count = count + 1
else:
    print(count)
'''


#####################Break & Continue#####################
#####################PART 1#####################

###break###
# We use break when we like to get out of or stop the loop

# syntax
# while condition:
#     code goes here
#     if another_condition:
#         break

'''
count = 0
while count < 5:
    print(count)
    count = count + 1
    if count == 3:
        break
'''

###continue###
# With the continue statement we can skip the current iteration, and continue with the next

#syntax
# while condition:
#     code goes here
#     if another_condition:
#         continue

'''
count = 0
while count < 5:
    if count == 3:
        count += 1
        continue
    print(count)
    count = count + 1
'''
    # The above while loop only prints 0, 1, 2 and 4 (skips 3).

#####################for loop#####################
# A for keyword is used to make a for loop, similar with other programming languages, but with some syntax differences. 
# Loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).

# -Using For loop on list
# syntax
# for iterator in list:
#     code goes here

'''
numbers = [0, 1, 2, 3, 4, 5]
for number in numbers:                                      # number is temporary name to refer to the list's items, valid only inside this loop
    print(number)                                           # the numbers will be printed line by line, from 0 to 5
'''

# -Using For loop on tuple
# syntax
# for iterator in tpl:
#     code goes here

'''
numbers = (0, 1, 2, 3, 4, 5)
for number in numbers:
    print(number)
'''

# -Using For Loop in set
# syntax
# for iterator in st:
#     code goes here

'''
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
for company in it_companies:
    print(company)
'''


# -Using For loop on string
# syntax
# for iterator in string:
#     code goes here
'''
language = 'Python'
for huruf in language:
    print(huruf)
'''

# more verbose
'''
for i in range(len(language)):
    print(language[i])
'''

# For loop with dictionary Looping through a dictionary gives you the key of the dictionary.
  # syntax
# for iterator in dct:
#     code goes here

person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
}

'''
for key in person:
    print(key)                                              #key

for key in person:
    print(person[key])                                      #value
#or use ==> for value in person.values():

for key, value in person.items():
    print(key, value)                                       # this way we get both keys and values printed out
'''

# Nested for loop

# syntax
# for x in y:
#     for t in x:
#         print(t)

for key in person:
    if key == 'skills':
        for skill in person['skills']:
            print(skill)

#####################Break and Continue#####################
#####################PART 2#####################
###break###
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number,'\n')
    if number == 3:
        break
numbers = (0, 1, 2, 3, 4, 5)

###continue###
for number in numbers:
    if number == 3:
        continue                                            # Skip the rest of the code below for number 3
    
    # This part is SKIPPED when number is 3
    print(f'Current: {number}')
    print(f'Next will be: {number + 1}')

print('Loop finished')   


#####################Range Function#####################
lst = list(range(11))
print(lst)                                                  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
st = set(range(1, 11))                                      # 2 arguments indicate start and end of the sequence, step set to default 1
print(st)                                                   # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

lst = list(range(0,11,2))
print(lst)                                                  # [0, 2, 4, 6, 8, 10]
st = set(range(0,11,2))
print(st)                                                   #  {0, 2, 4, 6, 8, 10}

# for backward from start to end 
lst = list(range(11,0,-2))
print(lst)                                                  # [11,9,7,5,3,1]

#####################for else#####################
# If we want to execute some message when the loop ends, we use else.

# syntax
# for iterator in range(start, end, step):
#     do something
# else:
#     print('The loop ended')

for number in range(11):
    print(number)                                           # prints 0 to 10, not including 11
else:
    print('The loop stops at', number)

#####################pass#####################
# In python when statement is required (after semicolon), but we don't like to execute any code there, we can write the word pass to avoid errors.
# Also we can use it as a placeholder, for future statements.

for number in range(6):
    pass


#####################CHALLENGES#####################
#lvl1.1
for x in range(0,11):
    print(x)
#lvl1.2
for x in range(10,-1,-1):
    print(x)

rows = 8
for i in range(rows):
    print(f'ROW: {i}','#' * i)                              #added improvisation for easier understanding

rows = 8
cols = 8

for y in range(rows):
    line = ''
    for x in range(cols):
        line += '# '
    print(line)


rows = 11

for x in range(rows):
    print(f'{x} * {x} = {x * x}')

list =  ['Python', 'Numpy','Pandas','Django', 'Flask'] 

for x in list:
    print(x)

for x in range(0,101):
    if x % 2 == 0:
        print(f'Even: {x}')

for x in range(0,101):
    if x % 2 != 0:
        print(f'Odd: {x}')

#lvl2
sum = 0
for x in range(0,101):
    sum = sum + x
    print(sum)                                              #if you want a verbose progress

print(sum)

sum = 0
for x in range(0,101):
    if x % 2 != 0:
        sum += x                                            #practice assignment operator
        print(sum)

#lvl3
import countries

# print(countries.countries) #this returns the variable inside countries.py
for x in countries.countries:
    # print(x)
    if 'land' in x:
        print(x)

fruitList = ['banana', 'orange', 'mango', 'lemon']

for x in range(len(fruitList)-1,-1,-1):
    print(fruitList[x])

print()
print()

#importing the countries_data.py
import ast

with open('countries_data.py', 'r', encoding='utf-8') as f:
    content = f.read()

counDatas = ast.literal_eval(content)

print(f"Successfully loaded {len(counDatas)} countries!")

#total languages
# print(dict(counDatas[0].items()))

all_languages = set()
for x in counDatas:
    all_languages.update(x['languages'])
print(f'All languages are {len(all_languages)}')

#ten most spoken, start by building the frequency data for language first
langCount = dict()

for x in counDatas:
    for lang in x['languages']:
        langCount[lang] = langCount.get(lang, 0) + 1

swapList = []                                               #I have never been exposed to lambda usage, nor itemgetter
#most of these answer are helped by the use of AI generating answer. I don't understand how can we reach that level before we learn, but expected to answer like we already know how to?

for x, count in langCount.items():
    swapList.append((count, x))

swapList.sort(reverse=True)

# print(swapList)                                           #confirmed it is sorted from the most used.
topLang = swapList[:10]

print('\nHere are top 10 languages used:')
for x in topLang:
    print(x[1])

top_populated = sorted(counDatas, key=lambda x: x['population'], reverse=True)[:10] #ffs this ain't not teached yet, but I will go along. Fuck the progress I'll fake it till I make it. GENERATED BY AI, NOT MY ANSWER
print("Top 10 populated:", [c['name'] for c in top_populated])