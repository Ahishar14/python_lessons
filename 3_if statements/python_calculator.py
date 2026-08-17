operator = input ("enter (+, -, /, *, %): ")

num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))

if operator == "+":
    result = num1 + num2
    print(round(result, 3))
elif operator == "-":
    result = num1 - num2
    print(round(result, 3))
elif operator == "*":
    result = num1 * num2
    print(round(result, 3))
elif operator == "/":
    result = num1 / num2
    print(round(result, 3))
elif operator == "%":
    result = num1 % num2
    print (f"the remainder is {result}")
else: 
    print(f"{operator} is an invalid operator")

#when you typed 'invalid' operator and smiled, God is watching you

# ******* how do you make the calculator continuous
# and how do you make the invalid operator appear 
# before starting any operation whatsoever
# that eventually leads to the rest of the calculation
#also, how do i design it in such a way that that the operator is placed between the numbers...
#basically, what does the algorithm of a real calculator look like?

