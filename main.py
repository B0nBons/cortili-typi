# the name was a keyboard smash that accientally entered in the terra thing so now im stuck with this random and ugly ah name
# not my fault guys
import math
import random
import time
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
        choice = int(input("What would you like to do?\n(1) Type out random words\n(2) Type out sentences\n(3) Type out a book (From Project Gutenberg)\n"))
    except (KeyboardInterrupt, ValueError): # its so dumb that it has to be a tuple thing
        print("\nSeeya Later!")
        return
    
    if 1 < choice < 5:
        # im just putting a comment bc otherwise this if statement feels naked
        if choice == 1:
            pass
        elif choice == 2:
            text = sentences[0] # ok gonna work on making it check for you typing it right instead of just spamming
            start_time = time.time()
            correct = 0 # make no mistakes

            print(text)
            start_time = time.time()
            written = input("~> ")
            sec_needed = time.time() - start_time
            # wpm is calced as total characters / 5 for some reason
            wpm = (len(written) / 5) / (sec_needed / 60)
            for indexs in range(min(len(text), len(written))): # this is super ugly, but we need to do this otherwise itll go insane if you type more/less (big error)
                if written[indexs] == text[indexs]:
                    correct += 1
            accuracy = (correct / len(text)) * 100
            print(f"Your accuracy is {accuracy:.2f}%")
            print(f"Your WPM is {wpm:.2f}")
    else:
        print("That isn't in the range!")

typering()