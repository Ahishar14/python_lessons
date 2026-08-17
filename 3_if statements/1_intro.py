# if = do something if true else do something else

#EXAMPLE 1
# age = int (input("how old are you?: "))

# #order of these matters
# #where you put which condition, for example 
# # >= 18, 30 fits, if you start with >=18, it 
# # still execute you are good to go instead of alc! 

# if age >= 30 :
#     print("alc!")
# elif age >= 18:
#     print ("you are good to go!")
# elif age <= 0:
#     print ("dont come out")
# else:
#     print ("too close to 15, sorry!")


#EXAMPLE 2

# response = input("would you like some food  (y/n)")

# if response == "y":
#     print("ayt, gatchu")
# else:
#     print("ayt, a laxative for you then")

# ***** QN(if response == "y") only returns yes for small yield
# and not capital Y, why, how can that be taken care of?


#EXAMPLE 3

# name = input ("what is your name?: ")
# if name == "":
#     print("you did not enter your name")
# else: 
#     print(f"hi {name}")

#****** QN (how do i make it such that after
#after you did not enter your name, it
#auto asks you to enter your name again?)




#BOOLEAN
#this one allows you to use the boolean therefore
#no need for comparisons, just the boolean

is_online = True
if is_online:
    print("this user is online")
else:
    print("this user does not like the internet")

is_online = False
if is_online:
        print("this user is online")
else:
    print("this user does not like the internet")

