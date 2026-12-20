# Name: Noel Plumadore
# Assignment: Temp Converter
# This one was pretty easy. The if statements were pretty straightforward. but I wish I could do my variables how I want without having to specify the variable type in their names
# 3 things I learned:
# Place your exit functions properly
# Use parentheses whenever you can in your equations
# Division will keep your numbers floats unless otherwise specified

# intro
print("Hello! This is Noel Plumadore's temperature converter.")

# enter initial temp
floatInTemp = float(input("Please enter a temperature: "))

# ask for format
strTypeTemp = input("Enter F if the temperature was in Fahrenheit or C if the temperature was in Celsius. ")

# if entered F, exit if greater than 212 and otherwise convert
if strTypeTemp == "F":
    if floatInTemp > 212.0:
        print("Temp cannot be greater than 212 degrees.")
        exit()
    else:
        floatCelsius = (5.0 / 9.0) * (floatInTemp - 32)
    print("The Celsius equivalent is " + format(floatCelsius, ".1f"))

# if entered C, exit if greater than 100 and otherwise convert
elif strTypeTemp == "C":
    if floatInTemp > 100.0:
        print("Temp cannot be greater than 100 degrees.")
        exit()
    else:
        floatFaren = ((9.0 / 5.0) * floatInTemp) + 32
    print("The Fahrenheit equivalent is " + format(floatFaren, ".1f"))

# if not entered C or F, exit
elif strTypeTemp != "C" or strTypeTemp == "F":
    print("Please enter F or C.")
    exit()