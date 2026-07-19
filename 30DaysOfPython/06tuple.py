""" 
Exercises: Level 1

1. Create an empty tuple
2. Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
3. Join brothers and sisters tuples and assign it to siblings
4. How many siblings do you have?
5. Modify the siblings tuple and add the name of your father and mother and assign it to family_members

### Exercises: Level 2

1. Unpack siblings and parents from family_members
1. Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
1. Change the about food_stuff_tp  tuple to a food_stuff_lt list
1. Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
1. Slice out the first three items and the last three items from food_stuff_lt list
1. Delete the food_stuff_tp tuple completely
1. Check if an item exists in  tuple:

- Check if 'Estonia' is a nordic country
- Check if 'Iceland' is a nordic country

  ```py
  nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
  ```

"""

a = tuple()
brother = ('Peter', 'James', 'Brody', 'Auckle')
sister = ('Gina', "Emmy", 'Erin', 'Meimei')
siblings = brother + sister
print(f"I have {len(siblings)} siblings")
family_members = list(siblings)
family_members.append('Mark')
family_members.append('Patricia')
family_members = tuple(family_members)
print(family_members)

print('\n')
#Level 2

siblings, parents = family_members[:8], family_members[8:]
print(siblings)
print(parents)
fruits = ('apel', 'mangga', 'jeruk')
vegetables = ('kol', 'sawi', 'petai')
animal_products = ('susu', 'keju', 'telur')

food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)
food_stuff_lt = list(food_stuff_tp)
middle_item_tp = food_stuff_tp[1:-1]
print(middle_item_tp)                                                                     #Consider that this is an error of understanding the command
#OR
middle_item_tp = food_stuff_tp[len(food_stuff_tp)//2]
print(middle_item_tp)
#don't need to do food_stuff_lt cause it is obviously the same
first_three = food_stuff_lt[0:3]
last_three = food_stuff_lt[-3:]
print(first_three,'\t',last_three)
del food_stuff_tp
# print(food_stuff_tp) would return undefined variable now

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)