#1
print("\n========( 1 )========\n")

a1=["Thirty","Days","of","Python"]
print(" ".join(a1))

#2
print("\n========( 2 )========\n")

a2=["Coding","For","All"]
print(" ".join(a2))

#3
print("\n========( 3 )========\n")

company = "Coding For All"

#4
print("\n========( 4 )========\n")
print(company)

#5
print("\n========( 5 )========\n")
print(len(company))

#6
print("\n========( 6 )========\n")
print(company.upper())

#7
print("\n========( 7 )========\n")
print(company.lower())

#8
print("\n========( 8 )========\n")
print(company.capitalize())
print(company.title())
print(company.swapcase())

#9
print("\n========( 9 )========\n")
print(company[0:6])

#10
print("\n========( 10 )========\n")
print(company.index("Coding"))

#11
print("\n========( 11 )========\n")

print(company.replace("Coding","Python"))

#12
print("\n========( 12 )========\n")
print("Python For Everyone".replace("Everyone","All"))

print("\n========( 13 )========\n")
print(company.split())

print("\n========( 14 )========\n")
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(", "))

print("\n========( 15 )========\n")
print(company[0])

print("\n========( 16 )========\n")
print(company[-1])

print("\n========( 17 )========\n")
print(company[10])

print("\n========( 18 )========\n")
name="Python For Everyone"
print("".join([word[0] for word in name.split()]))
print(name[0] + name[7] + name[11])

print("\n========( 19 )========\n")
name2=company
print(name2[0] + name2[7] + name2[11])
print("".join([word[0] for word in name2.split()]))

print("\n========( 20 )========\n")
print(company.index("C"))

print("\n========( 21 )========\n")
print("Python For All".index("F"))

print("\n========( 22 )========\n")
print(company.rfind("l"))

print("\n========( 23 )========\n")
sent= 'You cannot end a sentence with because because because is a conjunction'
print(sent.index("because"))

print("\n========( 24 )========\n")
print(sent.rfind("because"))

print("\n========( 25 )========\n")
print(sent.replace("because ",""))

print("\n========( 26 )========\n")
print(sent.find("because"))

print("\n========( 27 )========\n")
print(sent[:31] + sent[55:])

print("\n========( 28 )========\n")
print(company.startswith("Coding"))

print("\n========( 29 )========\n")
print(company.endswith("coding"))

print("\n========( 30 )========\n")
print('   Coding For All      '.strip(" "))

print("\n========( 31 )========\n")

print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

print("\n========( 32 )========\n")
library = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print("# ".join(library))

print("\n========( 33 )========\n")
print("I am enjoying this challenge.\nI just wonder what is next.")

print("\n========( 34 )========\n")

top = "Name\tAge\tCountry\tCity\nAsabeneh\t205\tFinland\tHelsinki"
print(top.expandtabs(10))

print("\n========( 35 )========\n")
radius =10
area = 3.14 * radius **2
print("The area of a circle with radius {} is {:.0f} meters square.".format(radius ,area))

print("\n========( 36 )========\n")
x = 8
y = 6
print("{} + {} = {}".format(x , y , x+y))
print("{} - {} = {}".format(x , y , x-y))
print("{} * {} = {}".format(x , y , x*y))
print("{} / {} = {:.2f}".format(x , y , x/y))
print("{} % {} = {}".format(x , y , x%y))
print("{} // {} = {}".format(x , y , x//y))
print("{} ** {} = {}".format(x , y , x**y))

