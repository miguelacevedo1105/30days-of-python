print("|{:>50}|".format("Hola"))
print("|{:<50}|".format("Hola"))
print("|{:^50}|".format("Hola"))
print("|\t\t\t{:.2f}\t\t\t|".format(3.14159))
a,b,c,d,e,f="Miguel"
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)
name = "migUel aCe"
print(name[0])
print(name[::-1])
print(name[0:5:2])

print(name.capitalize())
print(name.count("MI"))


string="good\tto\thear\tyou"
print(string.expandtabs(10))


challenge = 'thirty days of python'
print(challenge.rfind('y'))  # 16
print(challenge.rfind('th')) # 17

radius = 10
pi = 3.14
area = pi * radius ** 2
result = 'The area of a circle with radius {} is {}'.format(str(radius), str(area))
print(result) # The area of a circle with radius 10 is 314
a = "miguel"
b="g"
print(a.index(b,-4))




print("Miguel ace".isalnum())

print('½'.isnumeric())

print("miguel300".isidentifier())

list1 = ["hi" , "I" , "am" , "Miguel"]
print(' '.join(list1))

challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'