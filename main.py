# the name was a keyboard smash that accientally entered in the terra thing so now im stuck with this random and ugly ah name
# not my fault guys
import math
import random
import time
import typing # i didnt know typing was an import, kinda just typed it in for a joke
# my sister told me to make a typing simulator/trainer thingy, so i think the GREAT idea is gonna be to have a 
# typing sim that checks wpm and everything, BUT ALSO lets you paste in books from project gutenberg
# and type those out via beautifulsoup or something like that!!!!!! :D

def typering(): # i wanted to call it tpying but i think thats gonna error :(
    sentences = [
        "How many bugs can a bug-eater find if a bug could eat a slug?", # idk
        "The creature arises, day by day.",
        "It taps on a phone screen, hour after hour.",
        "The bird is the word.",
        "The flowers bloom every Spring, year after year.",
        "Mangoes this week, I bet it'll be kiwi next!" # not actually but itd be rlly cool if we did kiwis
        # add more later, this is just for a few to test
    ]

    # at some point, id like just continous, 5-6 lines of text (like all the typing games and such)

    random.shuffle(sentences)
    
    try:
        choice = input("What would you like to do?\n(1) Type out random words\n(2) Type out sentences\n(3) Type out a book (From Project Gutenberg)\n")