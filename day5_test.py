print("\n========( LEVEL 1 )========\n")
print("\n========( 01 )========\n")
empty_lst = []
print(empty_lst)

print("\n========( 02 )========\n")
items = ['dog' , 'cat' , 'rat' , 'bat' , 'bird', 'fish', 'tiger' , 'lion' , 'elephant' , 'monkey']
print(items)

print("\n========( 03 )========\n")
print("the length of items List is : ",len(items))

print("\n========( 04 )========\n")
print( "Get the first, middle and last item of the list are :\n" ,items[0] ,items[len(items)//2] ,items[-1])

print("\n========( 05 )========\n")
mixed_data_types = ['Miguel', 90, 200, 'single', 'No. 18, Section 2, Zhongshan Road, Zuoying District, Kaohsiung City 813']
print(mixed_data_types)

print("\n========( 06 )========\n")
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

print("\n========( 07 )========\n")
print(it_companies)

print("\n========( 08 )========\n")
print('number of companies in the list called (it_companies) is : \n',len(it_companies))

print("\n========( 09 )========\n")
print('The first company in (it_companies) list is : ',it_companies[0])
mid0 = len(it_companies) // 2 
print('The middle company in (it_companies) is : ',it_companies[mid0])
print('The last company in (it_companies) list is : ',it_companies[-1])

print("\n========( 10 )========\n")
it_companies[-2] = 'Mojang'
print(it_companies)

print("\n========( 11 )========\n")
it_companies.append('Samsung')
print(it_companies)

print("\n========( 12 )========\n")
mid1 = int(len(it_companies) * 0.5)
it_companies.insert(mid1, 'Meta')
print(it_companies)

print("\n========( 13 )========\n")
it_companies[0] = it_companies[0].upper()
print(it_companies)

print("\n========( 14 )========\n")
print('#;  '.join(it_companies))

print("\n========( 15 )========\n")
print('if Google is in the it_companies list? :',"Google" in it_companies)

print("\n========( 16 )========\n")
it_companies.sort()
print(it_companies)

print("\n========( 17 )========\n")
#it_companies.sort(reverse=True)
#print(it_companies)
it_companies.reverse()
print(it_companies)

print("\n========( 18 )========\n")
print(it_companies)
print(it_companies[0:3])

print("\n========( 19 )========\n")
print(it_companies[-3:])

print("\n========( 20 )========\n")
print(it_companies)
print(it_companies[4])

print("\n========( 21 )========\n")
it_companies.pop(0)
print(it_companies)

print("\n========( 22 )========\n")

del it_companies[3:5]
print(it_companies)

print("\n========( 23 )========\n")
it_companies.pop(-1)
print(it_companies)

print("\n========( 24 )========\n")
it_companies.clear()
print(it_companies)

print("\n========( 25 )========\n")
del it_companies
#print(it_companies)

print("\n========( 26 )========\n")
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
full_stack = front_end + back_end
print(full_stack)

print("\n========( 27 )========\n")
full_stack_copy = full_stack.copy()
full_stack_copy.insert( 5 , 'Python')
full_stack_copy.insert( 6 , 'SQL')
print(full_stack_copy)

print("\n========( LEVEL 2 )========\n")
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
print(ages)
ages.sort()
print(ages)
print('max age : ',max(ages))
print('min age : ',min(ages))
ages = ages + [max(ages) , min(ages)]
print(ages)

ages.sort()
mid3 = len(ages) // 2

if len(ages) % 2 == 1:
    median = ages[mid3]
else:
    median = (ages[mid3-1] + ages[mid3]) / 2
print('median age : ' , median)
print(ages)

average_age = sum(ages) / len(ages)
print('the average age is : ',average_age)

range_age = max(ages) - min(ages)
print('the range of the ages is : ',range_age)

value1 = abs(min(ages)-average_age)
value2 = abs(max(ages)-average_age)

if value1 > value2:
    print('the min age is farther from the average')
elif value1 < value2:
    print('the max age is farther from the average')
else:
    print('both are the same distance')


print("\n========( LEVEL 2：Find the middle country(ies) )========\n")


countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];



mid4 = len(countries) // 2
print(len(countries))

if len(countries) % 2 == 1:
    middle_country = countries[mid4]
    print('the middle country is : ',middle_country)
    
else:
    middle_countries = countries[mid4-1:mid4+1]
    print('the middle countries are : ',middle_countries)



    
print("\n========( LEVEL 2：Divide the countries )========\n")

if len(countries) % 2 == 1:
    countries_Dv1 =  countries[0:mid4+1]
    countries_Dv2 =  countries[mid4+1:]
else:
    countries_Dv1 =  countries[0:mid4]
    countries_Dv2 =  countries[mid4:]

print(len(countries_Dv1))
print(len(countries_Dv2))

countries_unpacking = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

country1, country2, country3, *scandic_countries = countries_unpaking
print(country1)
print(country2)
print(country3)
print(scandic_countries)

