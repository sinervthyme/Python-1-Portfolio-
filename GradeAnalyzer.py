# Name: Noel Plumadore
# Assignment: Grade Analyzer
# Reflection: I'm gonna be honest doing this assignment without using lists hurt. it hurt a lot. This code is disgusting. But I like using if statements
# I dropped the lowest grade by systematically sorting to find the lowest grade and then only including the scores not equal to the lowest grade in the average
# 3 things I learned:
# formatting specifications always make it a string so do it at the end if possible
# set placeholders
# use your ands and ors correctly

# names and test score inputs
strNameNTP = input("Name of person that we are calculating the grades for: ")
iFirstTestNTP = float(input("First test score: "))
iSecondTestNTP = float(input("Second test score: "))
iThirdTestNTP = float(input("Third test score: "))
iFourthTestNTP = float(input("Fourth test score: "))

# setting a default average placeholder float for later
average = 1.0

# making sure to exit program if the score entered is less than zero
if iFirstTestNTP < 0 or iSecondTestNTP < 0 or iThirdTestNTP < 0 or iFourthTestNTP < 0:
    print("Enter a  number greater than 0")
    exit()

strYesOrNoNTP = input("Would you like to drop the lowest grade? Y or N: ")

# if Y, figure out which test is the lowest grade
if strYesOrNoNTP == "Y":
    if iFirstTestNTP <= iSecondTestNTP and iFirstTestNTP <= iThirdTestNTP and iFirstTestNTP <= iFourthTestNTP:
        lowestGrade = iFirstTestNTP
    elif iSecondTestNTP <= iThirdTestNTP and iSecondTestNTP <= iFourthTestNTP:
        lowestGrade = iSecondTestNTP
    elif iThirdTestNTP <= iFourthTestNTP:
        lowestGrade = iThirdTestNTP
    else:
        lowestGrade = iFourthTestNTP
# there's probably a better way to do this but I'd have to use lists. this is how I excluded the lowest grade
    if iFirstTestNTP != lowestGrade and iSecondTestNTP != lowestGrade and iThirdTestNTP != lowestGrade:
        average = ((iFirstTestNTP + iSecondTestNTP + iThirdTestNTP) / 3)
    elif iFirstTestNTP != lowestGrade and iSecondTestNTP != lowestGrade and iFourthTestNTP != lowestGrade:
        average = ((iFirstTestNTP + iSecondTestNTP + iFourthTestNTP) / 3)
    elif iFirstTestNTP != lowestGrade and iThirdTestNTP != lowestGrade and iFourthTestNTP != lowestGrade:
        average = ((iFirstTestNTP + iThirdTestNTP + iFourthTestNTP) / 3)
    else:
        average = ((iSecondTestNTP + iThirdTestNTP + iFourthTestNTP) / 3)
# if N is entered just get the average
elif strYesOrNoNTP == "N":
    average = ((iFirstTestNTP + iSecondTestNTP + iThirdTestNTP + iFourthTestNTP)/4)
# exit if something else besides Y or N is entered
else:
    print("Please input Y or N to drop the lowest grade")
    exit()

# placeholder string for letter grade
strLetterGrade = ""

# calculate letter grade using average
if average >= 97.0:
    strLetterGrade = "A+"
elif 94.0 <= average <= 96.9:
    strLetterGrade = "A"
elif 90.0 <= average <= 93.9:
        strLetterGrade = "A-"
elif 87.0 <= average <= 89.9:
    strLetterGrade = "B+"
elif 84.0 <= average <= 86.9:
    strLetterGrade = "B"
elif 80.0 <= average <= 83.9:
    strLetterGrade = "B-"
elif 77.0 <= average <= 79.9:
    strLetterGrade = "C+"
elif 74.0 <= average <= 76.9:
    strLetterGrade = "C"
elif 70.0 <= average <= 73.9:
    strLetterGrade = "C-"
elif 67.0 <= average <= 69.9:
    strLetterGrade = "D+"
elif 64.0 <= average <= 66.9:
    strLetterGrade = "D"
elif 60.0 <= average <= 63.9:
    strLetterGrade = "D-"
else:
    strLetterGrade = "F"

# print output
print(strNameNTP + " has a letter grade of " + strLetterGrade)
print(strNameNTP + " has an average grade of " + format(average, ".1f"))
