# Noel Plumadore
# Assignment: Compound Interest
# I liked using the order of operations, using parentheses makes these feel like fun puzzles
# I had no idea how the number kept coming out so big, but I had to have the interest rate as a % instead of just a normal number...
# It helps the program read math problems in the formula left to right when it otherwise wouldn't be able to
# 1. divide a number inputted as a % by 100 in your statement
# 2. format comma separators and decimal rounding in one statement
# 3. I learned how interest rates work mathematically

pv = float(input("Principal Investment: "))
r = float(input("Interest Rate: "))
m = float(input("Compounding per Periods: "))
t = float(input("Number of Periods: "))

fv = pv * (1 + ((r/100) / m))**(m*t)

print('At the end of ' + str(t) + ' years you will have $' +
    str(format(fv, ',.2f')))