#sets don't allow duplicate (only unique item)

#Creating sets
st = set()
st = {'item1', 'item2', 'item3', 'item4'}

fruits = {'banana', 'orange', 'mango', 'lemon'}

#Checking an item
print(f"Does set fruits contain banana? {'banana' in fruits}")

#While list and tuples are using append(), set using add()
st.add('banana mambo')
print(st)

#Also adding multiple item can be done by using update() Have to use list argument

#if done incorrectly
    # st.update('item5', 'item6')
    # print(st)
        # {'banana mambo', 't', 'item4', 'e', 'item2', 'item3', '5', 'm', '6', 'item1', 'i'}

st.update(['item5', 'item6'])
print(st,'\n')

#now, the sets item have juggled order. But since sets doesn't have index, you cannot use x.sort() but rather newVariable = sorted(x)   
stSorted = sorted(st)
print(stSorted)

#Joining with union // update // | (pipe) symbol
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
print(fruits.union(vegetables),'\n')                                                           #OR print(fruits | vegetables) OR fruits.update(vegetables)

#Intersection (finding same item in different sets)
a1 = {'a', 'b', 'c', 'd'}
a2 = {'b', 'd'}
print(a1.intersection(a2),'\n')

#subset // superset
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.issubset(st1) # True
st1.issuperset(st2) # True

#difference is the opposite of intersection
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
print(st2.difference(st1)) # set() : st2 - st1
print(st1.difference(st2)) # {'item1', 'item4'} => st1\st2  : st2 - st1

# If two sets do not have a common item or items we call them disjoint sets. We can check if two sets are joint or disjoint using isdisjoint() method.
even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
even_numbers.isdisjoint(odd_numbers) # True, because no common item

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.isdisjoint(dragon)  # False, there are common items {'o', 'n'}

""" 
Exercises: Day 7
# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


### Exercises: Level 1
1. Find the length of the set it_companies
2. Add 'Twitter' to it_companies
3. Insert multiple IT companies at once to the set it_companies
4. Remove one of the companies from the set it_companies
5. What is the difference between remove and discard

### Exercises: Level 2
1. Join A and B
2. Find A intersection B
3. Is A subset of B
4. Are A and B disjoint sets
5. Join A with B and B with A
6. What is the symmetric difference between A and B
7. Delete the sets completely

### Exercises: Level 3
1. Convert the ages to a set and compare the length of the list and the set, which one is bigger?
2. Explain the difference between the following data types: string, list, tuple and set
3. _I am a teacher and I love to inspire and teach people._ How many unique words have been used in the sentence? Use the split methods and set to get the unique words.
"""

# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

len(it_companies) #1
it_companies.update(['Twitter']) #2
it_companies.update(['Cisco', 'Mikrotik', 'Huawei'])
print(it_companies, '\n')
it_companies.discard('Faceboo') #testing the error
it_companies.discard('Facebook') #The right syntax
#The difference is discard don't return error while remove has to be exact in the item or it will return error

#Level 2
print(A.union(B), '\n')
print(A.intersection(B), '\n')
print(f'Is A subset of B? {A.issubset(B)} \n')
print(f'Are A and B disjoint sets? {A.isdisjoint(B)} \n')
print(f'A with B joined would be {A.union(B)} \n while B with A would be {B.union(A)} \n Result are equal: {A.union(B)==B.union(A)} \n')
print(f'The symmetric difference between A and B is {B.difference(A)}') #The operand first order should be a superset
del A, B, it_companies
# print(A, B, it_companies) #Return variable not defined

#Level 3
setAge = set(age)
print(f"The difference between the length of the list and the set is {len(age)-len(setAge)} or {abs(len(setAge)-len(age))}") #learning absolute() on the go

""" 
The differences between string, list, tuple, and set
String is a immutable ordered sequence of characters. List is collection of items and can be modified, while tuple has similar built_in function with list, tuple is immutable and used for fixed items. Set is a collection of unordered item, non-indexed item. Set is mutable, but the element inside must be immutable that means no list or other standard set inside a set, and it cannot have duplicate item.
"""

# Corrected answer: "String is an immutable, ordered sequence of characters. List is a mutable collection of items. Tuple is similar to a list but is immutable, making it ideal for fixed data. Set is an unordered, mutable collection of unique items. While the set itself is mutable, its elements must be immutable (e.g., no lists or other sets inside), and it automatically rejects duplicates."

sentence = 'I am a teacher and I love to inspire and teach people'
word = sentence.split()
unique_word = set(word)
count_word = len(unique_word)
print(f"There are {count_word} unique words have used in the sentence. The words are: \n{sorted(unique_word)}")


#Example of real-life use case scenario GENERATED by AI!
# Finding candidates who have ALL required skills
def schedule_interview(candidate_name, skills):
    required = {"python", "aws", "docker"}
    
    if required.issubset(skills):
        print(f"✅ {candidate_name} has all required skills. Scheduling interview...")
        return True
    else:
        missing = required - skills
        print(f"❌ {candidate_name} is missing: {missing}")
        return False

# Test Data
candidate_a = {"java", "python", "aws", "docker", "k8s"}
candidate_b = {"python", "aws"}                                                           # Missing docker

schedule_interview("Alice", candidate_a)
schedule_interview("Bob", candidate_b)   