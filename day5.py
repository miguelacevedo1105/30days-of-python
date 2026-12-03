ages = [22, 19, 24, 25, 26, 24, 25, 24]
print(ages.count(24))

goodies = list()
print(goodies)
print()
lst = ['Asabeneh', 250, True, {'country': 'Finland', 'city': 'Helsinki'}]
print(lst[3])

fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4] # it returns all the fruits111111111111111111
# this will also give the same result as the one above
all_fruit = fruits[0:] # if we don't set where to stop it takes all the rest222222222222222222
orange_and_mango = fruits[1:3] # it does not include the first index3333333333333333
orange_mango_lemon = fruits[1:]#44444444444444444
orange_and_lemon = fruits[::-4] # here we used a 3rd argument, step. It will take every 2cnd item - ['banana', 'mango']
#555555555555

print('\n', '1', all_fruits ,'\n', '2',all_fruit ,'\n', '3',orange_and_mango ,'\n','4',orange_mango_lemon, '\n' ,'5',orange_and_lemon )


print( "miguel " in fruits )
print( "miguel " not in  fruits )

fruits.append("strawberry")
print(fruits)
fruits.insert(4,"Cherry")
print(fruits)


print('2026/12/03')
