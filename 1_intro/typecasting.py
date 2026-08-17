#typecasting is the process of converting a variable from one data type to another
#str(), float(), int(), bool()

# name = "who"
name = ''
age = 23
gpa = 4.5
is_student = False

#print (type(name))

gpa = int(gpa)
print (gpa)

# age = float (age)
# print (age)

#in an instance where you have more than one of age in the same 
#space like this, it takes on the first one

age = str(age)

# age + 1 #produces an error because these are two different data types

age += "1"
print (age)
print (type(age))

#name = "" returns false while name = "fasdf"
#returns true
name = bool(name)
print (name)

