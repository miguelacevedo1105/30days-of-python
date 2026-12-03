
age = int(input("your age: "))
print("your age is an",type(age))

height = float(input("your height: "))
print("your height is an", type(height))

x = (3+5j)
print("x is an", type(x))

base_tri = (int(input("enter base of triangle:")))
height_tri= (int(input("enter height of triangle:")))
area_tri = (base_tri * height_tri)/2
print("the area of the triangle is", area_tri)


a = int(input("enter side a of triangle:"))
b = int(input("enter side b of triangle:"))
c = int(input("enter side c of triangle:"))
perimeter_tri = (a+b+c)
print("the perimeter of the triangle is", perimeter_tri )


length_rec = int(input("enter the length of the rectangle: "))
width_rec = int(input("enter width of rectangle:"))
area_rec = length_rec * width_rec
perimeter_rec = 2*(length_rec + width_rec)
print("the area and the perimeter of the rectangle is ", area_rec, " and ", perimeter_rec)


pi= 3.14
r = int(input("the radius of the circle: "))
area_cir = pi * (r**2)
circumference = 2 * pi * r
print("the area of the circle is", area_cir)
print("the circumference of the circle is", circumference)



# Calculate the slope, x-intercept and y-intercept of y = 2x -2
# y = 2x -2 ===> m = 2, b = -2
m = 2
b = -2

slope8 = m
print("slope8 is", slope8)
#from y = 2x -2, we know y intercept is b when x = 0
y = b
print("y is" , y)
# from y = 2x -2 we can solve 0 = xm + b, -b = xm , x = -b/m
x = -b/ m
print("x is" , x )


x1 , y1 = 2 , 2
x2 , y2 = 6 , 10

slope9 = (y2 - y1) / (x2 - x1)
print("slope9 is", slope9)

Euclidean_dis = ((x2-x1)**2+(y2-y1)**2)**0.5
print("Euclidean distance is", Euclidean_dis)


print("####################")
print("______CompareSlope______")
print("####################")

print("Slope8 is : ",slope8)
print("Slope9 is : ",slope9)
print("Are They Equal? ",slope8 == slope9)



# Calculate the value of y (y = x^2 + 6x + 9) , different x values and figure out at what x value y is going to be 0.

value_x = -3
value_y = (value_x + 3)**2

print("when x is ", value_x," then y is", value_y)

for x in range(-6, 1):
    print(x, x**2 + 6*x + 9)


length_p = len("python")
print("the length of (Python) is：",length_p)
length_d = len("dragon")
print("the length of (dragon) is：", length_d)

compare_pd = length_p > length_d
print("The length of (pyhon) is grater then the length of (dragon):", compare_pd)



check_on1 , check_on2 = "on" in "python" , "on" in "dragon"
print("is the on world \"on\" inside python and dragon ?", check_on1 and check_on2)



word = "jargon" in "I hope this course is not full of jargon."
print("check if jargon is in the sentence :", word)


Oper = "on" not in "dragon" and "on"not in "python"
print("There is no 'on' in both dragon and python ：", Oper)


len_py = len("python")
flot_l = float(len_py)
print("type of value is ",type(flot_l) )
str_l = str(len_py)
print("type of value is now ",type(str_l) )

"""
remainder_num = int(input("give me a number : ")) % 2
print("Is your number even(True) or not(False) : ", remainder_num == 0)


"""
num18 = int(7 // 3)
con = int(2.7)
print("Is equal? ", num18 == con )


print("Check if type of '10' is equal to type of 10?  " ,
      type('10') == type(10) )



print("Check if int('9.8') is equal to 10 ?   ",
      int(float("9.8")) == 10 )


h = int(input("Enter hours: "))
rate = int(input("Enter rate per hour: "))
total_earn= h * rate
print("Your Weekly Earning is total : ", total_earn)



years = int(input("Enter number of years you have lived:  "))
sec = years * 31536000
print("You have lived for",sec,"seconds.")



for n in range(1 ,6):
    print(n , n**0 , n , n**2 , n**3)

