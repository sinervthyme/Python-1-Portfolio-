#Noel Plumadore
#Assignment: Real Estate With Lists
# Reflection: Im very happy to be using lists again. There were so many times where lists would have been useful and we're basically learning them our last week !?!?? I don't want to shame the course but it definitely caused me frustration before
# I had issues with loops this time, especially for loops
# a list is one variable with multiple points of data inside it that can be accessed with an index
# The planets one where it could have gone through a list instead of naming every planet/weight on a seperate line especially comes to mind


import math

nan = float("nan")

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

# get median from a given list

def getmedian(list):
    if len(list) % 2 != 0:
        median = list[len(list) // 2]
        return median
    else:
        medianone = list[len(list) // 2]
        mediantwo = list[(len(list) // 2) - 1]
        median = (medianone + mediantwo) / 2
        return median

# placeholder list

fSalesValues = []

# main logic, terminates if N and conitinues if Y

def main():
    while True:
        fsalesprice = getfloatinput("Enter the sales price: ")
        fSalesValues.append(fsalesprice)
        yn = input("Do you wish to continue? (y/n): ")
        if yn == "N":
            break
        elif yn == "Y":
            ""
        else:
            "Please only enter Y or N"
    return

# play through main function and collect values for list

main()

# sort values

fSalesValues.sort()

# placeholder for the total to be used outside of loops

total = 0

# total loop

for value in fSalesValues:
    total = total + value

# checks if the list has anything in it before naming properties (this part stumped me for a good while) and everything else

if len(fSalesValues) > 0:

    for value in range(len(fSalesValues)):
        print(
            f"""Property {value + 1} : $ {fSalesValues[value]:.2f}"""
        )

    strOutput = f""" 
    Minimum: ${fSalesValues[0]:.2f}
    Maximum: ${fSalesValues[-1]:.2f}
    Total: ${total:.2f}
    Average: ${total/len(fSalesValues):.2f}
    Median: ${getmedian(fSalesValues):.2f}
    Commission: ${total * 0.3:.2f}
    """
    print(strOutput)

