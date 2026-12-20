# Noel Plumadore
# Assignment: Compound Interest With Loops
# The logic was fine and honestly pretty fun to find the differences in the logic between the two loops, I'm just,,..not a finance person...so the phrases use kind of kept tripping me up and I ended up not updating the balance correctly through each loop. phooey!
# I don't see the heading prompts? Tell me if I just completely missed it. I filled in what I can but I can't answer questions up here I can't find

# prompt for deposit, interest rate, number of months and goal
fDeposit = float(input("Deposit (positive): "))
fInterest = float(input("Interest Rate (positive): "))
fInterest = fInterest/100
iNumberOfMonths = int(input("Number of Months (positive): "))
fGoal = int(input("Goal (can be zero but not a negative number): "))

# checking to see if the numbers are valid
if fDeposit <= 0 or fInterest <= 0 or iNumberOfMonths <= 0:
    print("Invalid input, please input numbers greater than zero")
    exit()

if fGoal < 0:
    print("Invalid input, please input a goal that's a positive number")
    exit()

# compute monthly interest rate
fMonthlyRate  = fInterest / 12

# set placeholder variables for goal calculations
fWantedAmount = 0
iMonthsPassed = 0

# create a running balance seperate from the initial deposit (this I had to add last to fix a bunch of bad outputs)
fRunningBalance = fDeposit

# compute total interest rate using the number of months inputted
while iMonthsPassed < iNumberOfMonths:
    fMonthInterest = fRunningBalance * fMonthlyRate
    fAccountBalance =  fRunningBalance + fMonthInterest
    fRunningBalance = fAccountBalance
    print("Month number: " + str(iMonthsPassed) + ", Account Balance: $" + str(format(fAccountBalance, '.2f')))
    iMonthsPassed += 1

# predict how many months it will take to reach goal amount
while fWantedAmount < fGoal:
    fMonthInterest = fRunningBalance * fMonthlyRate
    fAccountBalance = fRunningBalance + fMonthInterest
    fRunningBalance = fAccountBalance
    fWantedAmount = fAccountBalance
    iMonthsPassed += 1

# exit loop and print the months to get to goal
print("Months to get to your goal: " + str(format(iMonthsPassed)) + ", Final Amount: " + str(format(fWantedAmount, ',.2f')))
