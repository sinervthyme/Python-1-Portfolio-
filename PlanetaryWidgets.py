# Noel Plumadore
# Unsure what 'code name means?' The file name will be '10-11-26_Assignment' if that helps
# What I liked: I liked roundng the numbers, it was very satisfying
# What I struggled with: I struggled with the formatting. I was never taught data formatting in my programming classes, it's not syntax I'm familiar with
# I mostly just referenced the book. In there it was 12 positions, here its 10 positions
# I learned:
# How to restrict decimal points in a float
# how to format a minimum amount of positions
# how to round a number

nameInput = input("input your name: ")
weightInput = float(input("input your weight on earth: "))

mercury = round(weightInput * 0.38, 2)
venus = round(weightInput * 0.91, 2)
moon = round(weightInput * 0.165, 2)
mars = round(weightInput * 0.38, 2)
jupiter = round(weightInput * 2.34, 2)
saturn = round(weightInput * 0.93, 2)
uranus = round(weightInput * 0.92, 2)
neptune = round(weightInput * 1.12, 2)
pluto = round(weightInput * 0.066, 2)

print(nameInput + ", your weight on each planet is")
print("Mercury: ", format(mercury, '10,.2f'))
print("Venus: ", format(venus, '10,.2f'))
print("Our Moon: ", format(moon, '10,.2f'))
print("Mars: ", format(mars, '10,.2f'))
print("Jupiter: ", format(jupiter, '10,.2f'))
print("Saturn: ", format(saturn, '10,.2f'))
print("Uranus: ", format(uranus, '10,.2f'))
print("Neptune: ", format(neptune, '10,.2f'))
print("Pluto: ", format(pluto, '10,.2f'))