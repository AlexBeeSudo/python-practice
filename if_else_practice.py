#-----Program 1 -----
#Give a value, then check whether it equals 1.
# == checks if two things are equal. A single = assigns a value.

a = 1
if a == 1:
    print("a equals 1")
else:
    print("a is not equal to 1")


#------Program 2 ----------
#input() asks the user to type something and always gives back text.
#int() turns that text into a whole number so we can compare it to 10.
B= int(input("Enter a number: "))

# If B is less than 10, print "Too Small". Anything else lands in else.
if B < 10:
    print("Too small")
else:
    print("Perfect fit")

#-------Program 3--------
#Asks for the speed and turn it into a number.
speed = int(input("Enter your driving speed: "))

#Under 50 is fine. 50 or higher goes to else.
if speed < 50:
    print("Speed in limit")
else:
    print("Speed should be checked")


# ----- Program 4 -----
# Four possible answers, so we use if, elif, elif, else.
# Python checks from the top and stops at the first true condition.
age = int(input("Enter your age: "))

# 1 or younger. <= means "less than or equal to".
if age <= 1:
    print("You are an infant")
# Only reached if age is over 1, so this covers 2 through 12.
elif age < 13:
    print("You are a child")
# Only reached if age is 13 or more, so this covers 13 through 19.
elif age < 20:
    print("You are a teenager")
# Everything left over is 20 or older.
else:
    print("You are an adult")


# ----- Program 5 -----
# "Outside the range" means below 9 OR above 51.
# "or" means the condition is true if either side is true.
points = 5

if points < 9 or points > 51:
    print("Invalid points")
else:
    print("Valid points")


# ----- Program 6 -----
# Same logic as Program 5, with a different variable and messages.
# Change the 30 to other numbers to test it.
number = 30

if number < 9 or number > 51:
    print("Number is not valid")
else:
    print("Number is valid")
