import math

#CIRCUMFERENCE
#formula is 2 pi r
# radius = float (input('enter your radius: '))

# circumference = 2 * math.pi * radius

# # print (round(circumference, 2))
# print (f"answer is: {round(circumference, 2)}cm")


#AREA
#formula is pi r ^ 2

# radius = float (input("enter your radius: "))

# area = math.pi * radius **2

# print (f"the area is {round(area, 2)} cm^2")


#HYPOTENUESE OF A RIGHT ANGLED TRIANGLE
#a^2 + b^2 = c^2 
#therefore c = sqrt(a^2+b^2)

a = float(input("enter side a: "))
b = float(input("enter side b: "))

c = math.sqrt ( pow(a, 2) + pow(b, 2) )

print(f"value of c is: {round(c, 2)}cm")

