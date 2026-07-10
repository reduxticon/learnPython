""" 


### Exercises: Level 1

1. Declare an empty list
2. Declare a list with more than 5 items
3. Find the length of your list
4. Get the first item, the middle item and the last item of the list
5. Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
6. Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
7. Print the list using _print()_
8. Print the number of companies in the list
9. Print the first, middle and last company
10. Print the list after modifying one of the companies
11. Add an IT company to it_companies
12. Insert an IT company in the middle of the companies list
13. Change one of the it_companies names to uppercase (IBM excluded!)
14. Join the it_companies with a string '#;&nbsp; '
15. Check if a certain company exists in the it_companies list.
16. Sort the list using sort() method
17. Reverse the list in descending order using reverse() method
18. Slice out the first 3 companies from the list
19. Slice out the last 3 companies from the list
20. Slice out the middle IT company or companies from the list
21. Remove the first IT company from the list
22. Remove the middle IT company or companies from the list
23. Remove the last IT company from the list
24. Remove all IT companies from the list
25. Destroy the IT companies list
26. Join the following lists:

    ```py
    front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
    back_end = ['Node','Express', 'MongoDB']
    ```

27. After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.

### Exercises: Level 2

1. The following is a list of 10 students ages:

```sh
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
```

- Sort the list and find the min and max age
- Add the min age and the max age again to the list
- Find the median age (one middle item or two middle items divided by two)
- Find the average age (sum of all items divided by their number )
- Find the range of the ages (max minus min)
- Compare the value of (min - average) and (max - average), use _abs()_ method

1. Find the middle country(ies) in the [countries list](https://github.com/Asabeneh/30-Days-Of-Python/tree/master/data/countries.py)
1. Divide the countries list into two equal lists if it is even if not one more country for the first half.
1. ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. Unpack the first three countries and the rest as scandic countries.

"""

#Exercise begins!
lst = list()                                                                              #1
print(lst)                                                                                #1
lst = ['Python', 'PHP', 'SQL', 'Javascript', 'Java']                                      #2
print(lst)                                                                                #2
print(len(lst))                                                                           #3
first, *middle, last, = lst                                                               #4
print(f"{first} and then {', '.join(middle)}, and last but not least is {last}")          #4
mixed_data_types = ['Antonio', 99, 182, 'Not Married', 'Indonesia']                       #5
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']    #6
print(mixed_data_types)                                                                   #7
print(it_companies)                                                                       #7
print(f"The number of companies are {len(it_companies)}")                                 #8
firstCompany, *middleCompany, lastCompany = it_companies                                  #9
print(f"The first company is {firstCompany}, the middle are {', '.join(middleCompany)}. And the last one is {lastCompany}") #9
#challenge myself with adding ',' in the last .join(middleCompany)
def tidyWriting():                                                                        #9
    #access it_companies variable from above, since it is global by default
    if len(middleCompany) > 1:
        middle_str = ', '.join(middleCompany[:-1]) + ' and ' + middleCompany[-1]
    else:
        middle_str = middleCompany[0] if middleCompany else ''

    print(f"The first company is {firstCompany}, the middle are {middle_str}. And the last one is {lastCompany}")

tidyWriting()                                                                             #9
it_companies[0] = "Tesla"                                                                 #10
print(it_companies)                                                                       #10
it_companies.append('IT')                                                                 #11
print(it_companies)                                                                       #11
it_companies.insert(3, 'IT')                                                              #12
print(it_companies)                                                                       #12
it_companies[1] = it_companies[1].upper()                                                 #13 This need to re-assign the item which is a string, string is immutable
print(it_companies)                                                                       #13
itCompanies = '#; '.join(it_companies)                                                    #14
print(itCompanies)                                                                        #14
print('Tesla' in itCompanies)                                                             #15
print('Tesla' in it_companies)                                                            #15
print('Nvidia' in it_companies)                                                           #15
# sortedCompany = it_companies.sort() ==> This won't work because it modify the list, not returning any value
# print(sortedCompany) This is non-activated, since we use the original list below
it_companies.sort()                                                                       #16
print(it_companies)                                                                       #16
it_companies.reverse()                                                                    #17
print(it_companies)                                                                       #17
it_companies = it_companies[3:]                                                           #18 Slice is a read-only, need to re-assign
print(it_companies)                                                                       #18
it_companies = it_companies[:-3]                                                          #19 Just reverse it
print(it_companies)                                                                       #19
#first take on #20
# it_companies = it_companies[:1] + it_companies[1+1:]
# You could have use pop() ==> This modify the list
it_companies.pop(len(it_companies)//2)
print(it_companies)                                                                       #20
it_companies.pop(0)                                                                       #21 #22 #23 
print(it_companies)                                                                       #21
it_companies.clear()                                                                      #24
print(it_companies)                                                                       #24
del it_companies                                                                          #25
# print(it_companies) CAN'T because destroyed                                                                       #25
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux'] #26
back_end = ['Node','Express', 'MongoDB'] #26
print(joinedStack := ', '.join(front_end)+', '+', '.join(back_end))#26 using walrus for dense answer. Question: Is this a safe practice?
print(joinedStack) #okay the variable is here ##EDIT: Wrong logic, this makes it becomes string
# full_stack = joinedStack.copy() #the lesson says it is safer to use copy() so we would not modify the original variable, that this is a duplicate (not a reference toward the original)
full_stack = front_end + back_end #26
full_stack.insert(full_stack.index('Redux')+1, 'Python') #How do I insert multiple items? Forgot
full_stack.insert(full_stack.index('Redux')+1, 'SQL') #How do I insert multiple items? Forgot
print(full_stack) #27

# Exercise Level 2
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages)
print(min := min(ages))
print(max := max(ages))
print(ages[len(ages)//2]) #easiest median after sort? Just have to remember sort it first
print(average := sum(ages)/len(ages))
print(f"The range is {max-min}")

#compare min/max absolute
def compare():
    abs_min = abs(min-average)
    abs_max = abs(max-average)

    if abs_min > abs_max:
        print('Minimum is further from average')
    elif abs_min < abs_max:
        print('Maximum is further from average')
    else:
        print('Both are equidistant from the average')

compare()

#Now, the challenge asked to use the file from their own repo. I need to import requests
import requests
url = "https://raw.githubusercontent.com/Asabeneh/30-Days-Of-Python/master/data/countries.py"
response = requests.get(url)
exec(response.text)

print(countries) #For control group to see if division for firstEqual and lastEqual works or not
print('\n')
print(countries[len(countries)//2])
print(len(countries)%2) #It's not even
firstEqual = countries[:len(countries)//2]
lastEqual = countries[len(countries)//2+1:]
print('\n')
print(firstEqual)
print('\n')
print(lastEqual)

lastChallenge = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
aCountry, bCountry, cCountry, *scandic = lastChallenge
print(aCountry)
print(bCountry)
print(cCountry)
print(scandic)