# Noel Plumadore
# Paint Estimator
# I learned how to actually use dynamic formatting!! It's going to make things a lot easier with concationation going forward
# I messed up my scope, I kept trying to input prompts but I needed a while loop rather than just an if loop to do that.
# 1. You can use it any time after it's written and it will run that same code again automatically
# 2. You can return data to it and use it like a variable/assign it to variables
# Note: I kept getting messages that 'all function names should be lowercase' which isnt something I've ever heard to be honest but I just caved


import math
nan = float("nan")

# I struggled with this until the end. This has all the logic for the prompts/inputs

def getfloatinput(prompt):

    while True:
        try:

# makes a prompt, returns that prompt as a float and checks to see if it's valid

            userinput = input(prompt)
            number = float(userinput)

            if number <= 0:
                print("Invalid input, please enter a number greater than zero")
                continue
            else:
                return number
        except ValueError:
            print("Invalid input, please enter a number")

# this basically serves to be the strings containing prompts which will then be passed through the above function

fSqFeet = getfloatinput("Enter the square feet of the wall: ")
fPaintPrice = getfloatinput("Enter the paint price: ")
fFeetPerGal = getfloatinput("Enter the feet per gallon of paint: ")
fHoursPerGallon = getfloatinput("Enter the hours of labor per gallon of paint: ")
fChargePerHour = getfloatinput("Enter the charger per hour of labor: ")

# extra variables

strState = input("Enter the state the job will take place in: ")
strLastName = input("Enter the last name of the customer: ")

# math-based functions to get the total gallons, labor hours, paint cost and additional tax

def getgallonsofpaint():
    gallons = fSqFeet / fFeetPerGal
    return math.ceil(gallons)

def getlaborhours():
    totalhours = fHoursPerGallon * getgallonsofpaint()
    return totalhours

def getlaborcost():
    totalcost = fChargePerHour * getlaborhours()
    return totalcost

def getpaintcost():
    totalcost = fPaintPrice * getgallonsofpaint()
    return totalcost

def getsalestax():
    salestax = 0
    if strState == "CT" or strState == "VT":
        salestax = 0.06
        return salestax
    elif strState == "MA":
        salestax = 0.0626
        return salestax
    elif strState == "ME":
        salestax = 0.085
        return salestax
    elif strState == "RI":
        salestax = 0.07
        return salestax
    else:
        salestax = 0.0
    return salestax


#Creates a string and prints it to the console, also saving it to a file

def showcostestimate():
    totalgallons = getgallonsofpaint()
    totalhours = getlaborhours()
    paintcost = getpaintcost()
    laborcost = getlaborcost()

    totalnotax = paintcost + laborcost + getsalestax()
    taxofjob = totalnotax * getsalestax()
    totalcost = taxofjob + totalnotax

    fileoutput = f""" 
    Customer: {strLastName}
    
    Gallons Needed: {totalgallons}
    Hours Needed: {totalhours:.2f}
    
    Estimated Paint Cost: ${paintcost:.2f}
    Estimated Labor Cost: ${laborcost:.2f}
    Total No Tax: ${totalnotax:.2f}
    Tax of Job: ${taxofjob:2f}
    Total Cost: ${totalcost:.2f}
"""
    return fileoutput

def main(lastname):

    stringCost = showcostestimate()

    print(stringCost)

    filename = f"{lastname}_PaintJobOutput.txt"

    with open(filename, "w") as f:
        f.write(stringCost)

    print("file: " + filename + " created.")

# function is put into motion with 'strLastName' passed through to be used inside of it

main(strLastName)