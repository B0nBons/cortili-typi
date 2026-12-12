import math
import random
import time
import json
import urllib.request # throwback to when i was a lol chud and had to make a website scraper lol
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
    # i found an api that gives random sentences, but u need an acc, and then it doesnt work
    # so.... i think were gonna make an algo that just makes up sentences by itself, via a few large csvs of past/present/future tenses, subjects, verbs, etc 

    # at some point, id like just continous, 5-6 lines of text (like all the typing games and such)

    random.shuffle(sentences)
    while True:
        try:
            choice = int(input("What would you like to do?\n(1) Type out random words\n(2) Type out sentences\n(3) Type out a book (From Project Gutenberg)\n(4) Take a break from typing, and play a short game!\n"))
        except (KeyboardInterrupt, ValueError): # its so dumb that it has to be a tuple thing
            print("\nSeeya Later!")
            return
        
        if 0 < choice < 5:
            # im just putting a comment bc otherwise this if statement feels naked
            if choice == 1:
                # we use random word api
                num_words_grab = 0
                try:
                    while True:
                            user_suggest = int(input("How many words would you like to type out? (1, 100, 1000, etc)? "))
                            if user_suggest <= 0 or user_suggest > 5000:
                                raise ValueError
                            break
                except ValueError:
                    print("Try again. Anywhere from 1 - 5000 words should be good.")
                url = f"https://random-word-api.herokuapp.com/word?number={user_suggest}"
                with urllib.request.urlopen(url, timeout=10) as pls_work: # why is it two ls
                    response = json.load(pls_work)
                # IT WORKS! i just put it in one too many while true loops
                attempt_word = 0
                total_chars = 0
                start_time = time.time() # time.time.time.time, who named this stuff????
                try:
                    for word in response:
                        while True:
                            total_chars += len(word)
                            print(word)
                            # NOTE to check is theres a clearscreen kinda func
                            written = input("~> ").strip()
                            attempts += 1
                            if written == word:
                                break
                            print("Incorrect, please try again!")

                    sec_needed = time.time()
                    wpm = (total_chars / 5) / (sec_needed)
                    accuracy = (len(response) / attempts) * 100
                    print(f"Your accuracy is {accuracy:.2f}")
                    print(f"Your WPM is {wpm:.2f}")
                except KeyboardInterrupt:
                    print("Alright! We'll end it here then.")

            elif choice == 2:
                text = sentences[0] # ok gonna work on making it check for you typing it right instead of just spamming
                start_time = time.time()
                correct = 0 # make no mistakes

                print(text)
                start_time = time.time()
                written = input("~> ").strip()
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

typering() # i honestly shouldve made this into funcs, this is getting so ugly :(