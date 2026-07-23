#####################CREATE#####################

empty_dict = {}
dct = {
    'key1': 'value1',
    'key2': 'value2',
    'key3': 'value3',
    'key4': 'value4'
}

person = {
    'fname': 'Antonio',
    'lname': 'Lord',
    'age': 199,
    'country': 'German',
    'is_married': True,
    'skills': ['JS', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Corporate Kings',
        'zipcode': '199551'
    }
}

#####################READ#####################

print(len(person))                                          #length is defined by key
print(person['fname'])                                      #this return ERROR if key doesn't exist
# print(person['fnamee']) #returns ERROR
print(person.get('fname'))                                  #won't return ERROR if key doesn't exist
print(person.get('fnamee'))                                 #won't return ERROR

#####################UPDATE#####################

dct['key5'] = 'value5'                                      #add new item (key & value)
# print(dct)
dct['key1'] = 'newValueOne'
# print(dct)
print(f'Is key5 exists in dct? {"key5" in dct} \n')

dct_copy = dct.copy()                                       #copy the dictionary to avoid mutation of the original variable
keys = dct.keys()                                           #getting dictionary keys (changes to list)
values = dct.values()                                       #getting dictionary values (changes to list)
items = dct.items()                                         #getting item (changes to tuples)
print(keys, '\n')
print(values, '\n')

dct.update({'key1': 'newVALUEONE'})                         #is also same

#####################DELETION#####################

dct.pop('key1')                                             #remove specific item; same as => del dct['key1']
print(dct, '\n')
dct.popitem()                                               #remove the last item
print(dct, '\n')
dct.clear()                                                 #clear the items
print(dct)
del dct                                                     #the same as other datatypes, this removes the variable entirely


print()
print()
print()
#####################CHALLENGES#####################

""" 
Exercises: Day 8
 1 Create an empty dictionary called dog
 2 Add name, color, breed, legs, age to the dog dictionary
 3 Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
 4 Get the length of the student dictionary
 5 Get the value of skills and check the data type, it should be a list
 6 Modify the skills values by adding one or two skills
 7 Get the dictionary keys as a list
 8 Get the dictionary values as a list
 9 Change the dictionary to a list of tuples using items() method
 10 Delete one of the items in the dictionary
 11 Delete one of the dictionaries
"""

dog = dict()                                                #1
dog['name'] = 'Doggy'
dog.update({
    'name': 'Doggo',
    'color': 'blue',
    'breed': 'alien',
    'age': 100
})                                                          #2 using update() while the tutor don't teach, but we will try to be creative

#2 another interesting thing to learn is to combine update(zip($key, $value)) but that's for another day
print(dog)
print()
print()

student = {
    'first_name': 'Antonio',
    'last_name': 'Red',
    'gender': 'Male',
    'age': 250,
    'marital status': 'is_married',
    'skills': ['Python', 'PHP', 'SQL', 'Regex']
}                                                           #3 Also try to improvise, by adding the item through UPDATING with the current tutor's technique

student['country'] = 'Nusantara'
student['address'] = {
    'street': 'Jalan Kemakmuran nomor 1, Provinsi Atlantis',
    'zipcode': 999999
}                                                           #3
print(student)
print(len(student))                                         #4
print(f'{student['skills']} is a {type(student['skills'])} \n \n \n') #5
student['skills'].extend(['Assembly', 'Rust', 'Go'])        #6 I use extend from list built-in function to add multiple item inside iterable
studentKeys = student.keys() #7
studentValues = student.values() #8
studentItems = student.items() #9
print(f'Here are the Reading of student datas \n\n KEYS: {studentKeys} \n\n VALUES: {studentValues} \n\n ITEMS: {studentItems} ')
student.pop('country') #10
print(student)
del student['address'] #11 asked for one of the dictionaries, so I deleted the address dictionary.
print(student)