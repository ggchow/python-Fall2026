# FILE NAME - calc.py

# NAME: Gavin Ganschow
# DATE: October 30, 2026
# BRIEF DESCRIPTION: This program asks the user to enter two numbers, then calls functions from the calc_util.py module to perform addition, subtraction, multiplication, and division. It displays all four results and ends with a goodbye message.  



# 1. Make sure you fill out the comments above
# 2. Write your code in the proper spot
# 3. Be sure to answer the Reflection Questions and Attestation below
# 4. The Sample Output has been included in this code for your convenience


########## ENTER YER CODE BELOW THIS LINE ##########

import calc_util

def main():
    print("Welcome to the Calculator")

    num1 = float(input("What is the first number? "))
    num2 = float(input("What is the second number? "))

    print("SUM = ", calc_util.add(num1, num2))
    print("DIFFERENCE = ", calc_util.subtract(num1, num2))
    print("PRODUCT = ", calc_util.multiply(num1, num2))
    print("QUOTIENT = ", calc_util.divide(num1, num2))

    print("Have a nice, mathy day.")


main()








########### END YER CODE ABOVE THIS LINE ###########




########################################
#          SAMPLE OUTPUT
########################################

'''

Welcome to the Calculator

What is the first number? 10
What is the second number? 5

SUM =  15.0
DIFFERENCE =  5.0
PRODUCT =  50.0
QUOTIENT =  2.0

Have a nice, mathy day.
'''


'''
Welcome to the Calculator

What is the first number? 0
What is the second number? 1

SUM =  1.0
DIFFERENCE =  -1.0
PRODUCT =  0.0
QUOTIENT =  0.0

Have a nice, mathy day.

'''


########################################
#          REFLECTION QUESTIONS
########################################

'''

1. What was the hardest part of completing this lab? 
# Making sure the files correctly imports and calls the functions from calc_util.py





2. How did you decide if the functions in the `calc_util` module should return or print?
#I decided the functions in calc_util.py should use return because their purpose is to perform calculations and send the results back to the main program.The calc.py file then uses print() to display those results to the user.




'''
