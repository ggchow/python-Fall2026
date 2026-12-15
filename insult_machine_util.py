#Gavin Ganschow
# October 30, 2026
# This program uses a custom Python module to generate random, humorous insults. It allows the user to view all insults, receive one or multiple random insults, personalize an insult with their name, and display a welcome and goodbye message.


import random

# You need to add at least five more insults (for a total of at least six)
# Insert your insults into the strings in the list.
insults = [
    'You look like a bunch of rocks',
    'Your brain is still buffering.',
    'You bring a whole new meaning to trial and error.',
    'You are about as useful as a screen door on a submarine.',
    'Your ideas need a software update.',
    'You make a participation trophy look well-earned.'
]

def welcome():
   print("---------------------------------")
   print("Welcome to the Insulternator 3500")
   print("---------------------------------")


def show_all_insults():
    print(insults)


def one_insult():
    print(random.choice(insults))

    
def two_insults():
    print(random.choice(insults))
    print(random.choice(insults))


def insult_specific_name(name):
    print(name + ", here is your insult: " + random.choice(insults))


def insult_x_number_of_insults(num):
    for i in range(num):
        print(random.choice(insults))

def goodbye():
    print("---------------------------------------------")
    print("Thank you for playing the Insulternator 3500!")
    print("---------------------------------------------")   



