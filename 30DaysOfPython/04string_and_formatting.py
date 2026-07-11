# Exercises - Day 4

# 1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
# 2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
# 3. Declare a variable named company and assign it to an initial value "Coding For All".
# 4. Print the variable company using _print()_.
# 5. Print the length of the company string using _len()_ method and _print()_.
# 6. Change all the characters to uppercase letters using _upper()_ method.
# 7. Change all the characters to lowercase letters using _lower()_ method.
# 8. Use capitalize(), title(), swapcase() methods to format the value of the string _Coding For All_.
# 9. Cut(slice) out the first word of _Coding For All_ string.
# 10. Check if _Coding For All_ string contains a word Coding using the method index, find or other methods.
# 11. Replace the word coding in the string 'Coding For All' to Python.
# 12. Change "Python for Everyone" to "Python for All" using the replace method or other methods.
# 13. Split the string 'Coding For All' using space as the separator (split()) .
# 14. "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.
# 15. What is the character at index 0 in the string _Coding For All_.
# 16. What is the last index of the string _Coding For All_.
# 17. What character is at index 10 in "Coding For All" string.
# 18. Create an acronym or an abbreviation for the name 'Python For Everyone'.
# 19. Create an acronym or an abbreviation for the name 'Coding For All'.
# 20. Use index to determine the position of the first occurrence of C in Coding For All.
# 21. Use index to determine the position of the first occurrence of F in Coding For All.
# 22. Use rfind to determine the position of the last occurrence of l in Coding For All People.
# 23. Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 24. Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 25. Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 26. Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 27. Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
# 28. Does 'Coding For All' start with a substring _Coding_?
# 29. Does 'Coding For All' end with a substring _coding_?
# 30. '&nbsp;&nbsp; Coding For All &nbsp;&nbsp;&nbsp; &nbsp;' &nbsp;, remove the left and right trailing spaces in the given string.
# 31. Which one of the following variables return True when we use the method isidentifier():
#     - 30DaysOfPython
#     - thirty_days_of_python
# 32. The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
# 33. Use the new line escape sequence to separate the following sentences.
#     ```py
#     I am enjoying this challenge.
#     I just wonder what is next.
#     ```
# 34. Use a tab escape sequence to write the following lines.
#     ```py
#     Name      Age     Country   City
#     Asabeneh  250     Finland   Helsinki
#     ```
# 35. Use the string formatting method to display the following:

# ```sh
# radius = 10
# area = 3.14 * radius ** 2
# The area of a circle with radius 10 is 314 meters square.
# ```

# 36. Make the following using string formatting methods:

# ```sh
# 8 + 6 = 14
# 8 - 6 = 2
# 8 * 6 = 48
# 8 / 6 = 1.33
# 8 % 6 = 2
# 8 // 6 = 1
# 8 ** 6 = 262144
# ```


def c1():
    a = "Thirty"
    b = "day"
    c = "of"
    d = "Python"
    print(a + b + c + d)                                                                  # Have to be string to do this
    print(a, b, c, d)                                                                     # Is already combining variables with separator
    print(a, b, c, d, sep=" # ")                                                          # Custom separator


# c1()


def training():
    a = "Coding"
    b = "For"
    c = "All"
    # The code is tidied with Align Tail Comments with Hotkey CTRL+ALT+A
    print(a, b, c)                                                                        # 2
    company = f"{a} {b} {c}"                                                              # 3
    print(company)                                                                        # 4
    print(f"the length of the text is {len(company)}")                                    # 5
    print(company.upper())                                                                # 6
    print(company.lower())                                                                # 7
    print(company.capitalize())                                                           # 8
    print(company.title())                                                                # 8
    print(company.swapcase())                                                             # 8
    print(company[6:])                                                                    # 9
    print(company.find(a))                                                                # 10
    print(company.index(a))                                                               # 10
    print(a in company)                                                                   # 10
    print(
        newCompany := company.replace("Coding", "Python").replace("All", "Everyone")
    )                                                                                     # 11 using walrus operator to assign a value to new variable at the same time print it
    print(newCompany.replace("Everyone", "All"))                                          # 12
    print(newCompany.split())                                                             # 13
    siliconValley = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"             # 14
    print(siliconValley.split(", "))                                                      # 14
    print(company[0])                                                                     # 15
    print(len(company) - 1)                                                               # 16
    print(f'The 10th index of company is "{company[10]}"')                                # 17
    acrCompany = "".join([n[0] for n in company.split()])                                 # 18
    print(acrCompany)                                                                     # 18
    acrNewCompany = "".join([n[0] for n in newCompany.split()])                           # 19
    print(acrNewCompany)                                                                  # 19
    print(company.find("C"), company[company.index("C")])                                 # 20
    print(company.find("F"))                                                              # 21
    print(company.rfind("l"))                                                             # 22
    advice = (
        "You cannot end a sentence with because because because is a conjunction"         # 23
    )
    print(advice.index("because"))                                                        # 23
    print(advice.rindex("because"))                                                       # 24
    print(
        newAdvice := advice.replace('because because because', '')
    )                                                                                     #25 and 27
    print(advice.find('because'))                                                         #26
    print(company.startswith('Coding'))                                                   #28k
    print(company.endswith('coding'))                                                     #29
    dirty = '   Coding For All      '                                                     #30
    print(dirty.strip())                                                                  #30 strip/lstrip/rstrip
    whichA = '30DaysOfPython'                                                             #31
    whichB = 'thirty_days_of_python'                                                      #31
    print(f'Is {whichA} an identifier? {whichA.isidentifier()}')                          #31
    print(f'Is {whichB} an identifier? {whichB.isidentifier()}')                          #31
    print(' '.join(['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']))                   #32
    print('I am just enjoying this challenge.\nI just wonder what is next')               #33
    print('Name\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinki')                   #34
    radius = 10                                                                           #35
    area = 3.14*radius**2                                                                 #35
    print(f'radius\t= {radius}\narea\t= 3.14 * {radius} ** 2\nThe area of a circle with radius {radius} is {area:.0f} meters square.') #35
    a, b = 8, 6                                                                           #36 This is one liner assignment
    print(f"{a}+{b}={a+b}\n{a}-{b}={a-b}\n{a}*{b}={a*b}\n{a}/{b}={a/b:.2f}\n{a}%{b}={a%b}\n{a}//{b}={a//b}\n{a}**{b}={a**b}") #36





training()
