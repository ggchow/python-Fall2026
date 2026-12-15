# FILE NAME - password_strength_analyzer.py

# NAME: Gavin Ganschow 
# DATE: October 24, 2026
# BRIEF DESCRIPTION: This code evaluates a password based on its length, uppercase letters, lowercase letters, numbers, and special characters. It assigns points to each category according to the scoring rules, calculates the total score and strength percentage, and displays a summary report of the password’s results. 



# 1. Make sure you fill out the comments above
# 2. Write your code in the proper spot
# 3. Be sure to answer the Reflection Questions and Attestation below
# 4. The Sample Output has been included in this code for your convenience


import random


########## ENTER YER CODE BELOW THIS LINE ##########


password = input("Enter your password: ")

length = len(password)
uppercase = sum(1 for char in password if char.isupper())
lowercase = sum(1 for char in password if char.islower())
numbers = sum(1 for char in password if char.isdigit())
special = sum(1 for char in password if not char.isalnum())

# Length points
if length < 8:
    length_points = 0
elif length <= 15:
    length_points = 5
else:
    length_points = 8

# Uppercase points
if uppercase == 0:
    uppercase_points = 0
elif uppercase == 1:
    uppercase_points = 2
elif uppercase == 2:
    uppercase_points = 4
else:
    uppercase_points = 8

# Lowercase points
if lowercase == 0:
    lowercase_points = 0
elif lowercase == 1:
    lowercase_points = 2
elif lowercase == 2:
    lowercase_points = 4
else:
    lowercase_points = 8

# Number points
if numbers == 0:
    number_points = 0
elif numbers == 1:
    number_points = 2
elif numbers == 2:
    number_points = 4
else:
    number_points = 8

# Special character points
if special == 0:
    special_points = 0
elif special == 1:
    special_points = 2
elif special == 2:
    special_points = 4
else:
    special_points = 8

# Calculate total score and percentage
total_points = (
    length_points + uppercase_points + lowercase_points
    + number_points + special_points
)

total_score = total_points / 40
strength_percentage = total_score * 100

# Display report
print("\nPassword Analysis Report")
print("-------------------------")
print(f"LENGTH: {length_points} points ({length} characters)")
print(f"UPPERCASE: {uppercase_points} points ({uppercase} uppercase letter(s))")
print(f"LOWERCASE: {lowercase_points} points ({lowercase} lowercase letter(s))")
print(f"NUMBERS: {number_points} points ({numbers} number(s))")
print(f"SPECIAL CHARACTERS: {special_points} points ({special} special character(s))")

print(f"\nTotal Score: {total_score}")
print(f"Strength Percentage: {strength_percentage}%")





########### END YER CODE ABOVE THIS LINE ###########










########################################
#          SAMPLE OUTPUT
########################################

'''
Enter your password: password

Password Analysis Report
-------------------------
LENGTH: 5 points (8 characters)
UPPERCASE: 0 points (0 uppercase letter(s))
LOWERCASE: 8 points (8 lowercase letter(s))
NUMBERS: 0 points (0 number(s))
SPECIAL CHARACTERS: 0 points (0 special character(s))

Total Score: 0.325
Strength Percentage: 32.5%
'''

'''
Enter your password: p@$$WORD

Password Analysis Report
-------------------------
LENGTH: 5 points (8 characters)
UPPERCASE: 8 points (4 uppercase letter(s))
LOWERCASE: 2 points (1 lowercase letter(s))
NUMBERS: 0 points (0 number(s))
SPECIAL CHARACTERS: 8 points (3 special character(s))

Total Score: 0.575
Strength Percentage: 57.49999999999999%
'''

'''
Enter your password: 123PASwor

Password Analysis Report
-------------------------
LENGTH: 5 points (9 characters)
UPPERCASE: 8 points (3 uppercase letter(s))
LOWERCASE: 8 points (3 lowercase letter(s))
NUMBERS: 8 points (3 number(s))
SPECIAL CHARACTERS: 0 points (0 special character(s))

Total Score: 0.725
Strength Percentage: 72.5%
'''

'''
Enter your password: 123pasWOR!@#

Password Analysis Report
-------------------------
LENGTH: 5 points (12 characters)
UPPERCASE: 8 points (3 uppercase letter(s))
LOWERCASE: 8 points (3 lowercase letter(s))
NUMBERS: 8 points (3 number(s))
SPECIAL CHARACTERS: 8 points (3 special character(s))

Total Score: 0.925
Strength Percentage: 92.5%
'''

'''
Enter your password: 123pasWOR!@#888888888888

Password Analysis Report
-------------------------
LENGTH: 8 points (24 characters)
UPPERCASE: 8 points (3 uppercase letter(s))
LOWERCASE: 8 points (3 lowercase letter(s))
NUMBERS: 8 points (15 number(s))
SPECIAL CHARACTERS: 8 points (3 special character(s))

Total Score: 1.0
Strength Percentage: 100.0%
'''


########################################
#          REFLECTION QUESTIONS
########################################

'''

1. This is one of your first experiences with larger programs - what are three things
   that were challenging for you?
# assigning points, calculating the final score, and counting characters






'''



########################################
#            ATTESTATION
########################################

'''
It is critical in this class that you understand the concepts as we explore them because
those concepts are required understanding for entry level programming. Reliance on resources
like AI and internet sites like Chegg, CourseHero, StackOverflow, and general Google results
may impede your understanding. Please rate how well you understand the concepts in this lab: 

[ ] I understand very little about this lab.
[X] I am about 50/50 on this lab; I get parts of it but not the whole picture.
[ ] I pretty much get it.
[ ] I'm solid. Totally got it.

'''