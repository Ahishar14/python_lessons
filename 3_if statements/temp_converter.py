#F = (C * (9/5)) + 32
#C = ((F - 32) * (5/9))

unit = input("celcius(C) or Fahreneit(F)?: ")
temp = float(input("enter temperature: "))

if unit == "C":
    temp = (temp * (9/5)) +32
    print (f"temperature is {round(temp, 1)} degrees F")
elif unit == "F":
    temp = ((temp - 32) * (5/9))
    print (f"temperature is {round(temp, 1)} degrees C")
else:
    print("kelvin does not like wiseckers")