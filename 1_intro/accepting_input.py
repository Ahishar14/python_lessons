#input() = a function that prompts a user to input data
#returns data as a a string

#input() #prompts user to enter data within the terminal

name = input ("what is your name?: ")
age = input ("how old are you?: ")
#input stores age as a string therefore you have to convert it to an integer

#alternative is
#age = int (input(how old are you?: ))

age = int(age)
age = age + 1
print (f"hello {name}!")
print ("HAPPY BIRTHDAY")
print (f"you are {age} years old")