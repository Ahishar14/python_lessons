#formula 
#pounds = weight * 2.205
#kilograms = weight / 2.205

# mass = float(input("enter mass: "))
# unit = input("enter units (K for kilograms / L for pounds): ")

# if unit == "K":
#     mass = mass * 2.205
#     unit = "Lbs"
#     print (f"you are {round(mass, 1)} {unit}")
# elif unit == "L":
#     mass = mass / 2.205
#     unit = "Kgs"
#     print (f"you are {round(mass), 1} {unit}")
# else:
#     print ("this deserves a yo mama joke") 


#formula 
#pounds = weight * 2.205
#kilograms = weight / 2.205

value = float(input("enter weight: "))
si_unit = input("enter si unit: ")

if si_unit == "K":
    value = value * 2.205
    si_unit = "lb"
    print (f"your value is {round(value, 1)} {si_unit}")
elif si_unit == "Lbs" :
    value = value / 2.205
    si_unit = "kgs"
    print (f"your value is {round(value, 1)} {si_unit}")
else:
    print ("you have a ...")

