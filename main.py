import math
import random
import time
import json
import urllib.request # throwback to when i was a lol chud and had to make a website scraper lol
import pygame # only for the music mixer, otherwise we HATE pygame
# typing sim that checks wpm and everything, BUT ALSO lets you paste in books from project gutenberg
# and type those out via beautifulsoup or something like that!!!!!! :D
from wordl import mainloop # im so happy it works (kinda)
import argparse
import shutil
import sys
import os

def resource_path(filename):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, filename)


# Command-line arguments
parser = argparse.ArgumentParser()
parser.add_argument("--secret", action="store_true")
args = parser.parse_args()

if args.secret:
    shutil.copyfile(resource_path("secret.png"), "secret.png")
    print("Secret extracted!")
    sys.exit()
# stolen from my old cs teacher

try:
    music = ["tentativeahh.wav", "basic_intro_loop.wav"]
    music_ch = random.choice(music)
    pygame.mixer.init()
    pygame.mixer.music.load(music_ch)
    pygame.mixer.music.play()
except Exception as err:
    print(f"Due to an error, you will not get to listen to music.. Error {err}")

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
                            else:
                                break
                except ValueError:
                    print("Try again. Anywhere from 1 - 5000 words should be good.")
                url = f"https://random-word-api.herokuapp.com/word?number={user_suggest}"
                with urllib.request.urlopen(url, timeout=10) as pls_work: # why is it two ls
                    response = json.load(pls_work)
                # IT WORKS! i just put it in one too many while true loops
                attempts = 0
                total_chars = 0
                start_time = time.time() # time.time.time.time, who named this stuff????
                try:
                    for word in response:
                        while True:
                            print(word)
                            # NOTE to check is theres a clearscreen kinda func
                            written = input("~> ").strip()
                            attempts += 1
                            if written == word:
                                total_chars += len(word)
                                break
                            print("Incorrect, please try again!")

                    sec_needed = time.time() - start_time # i forgot time.time is that dumb amount of time before some day
                    wpm = (total_chars / 5) / (sec_needed / 60)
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

            elif choice == 3: # idk why but this just isnt running??? IT WAS BC I DID WRONG INDENTATION
                print("Follow theesse instructions carefully!!!")
                print("Please ONLY give the EBOOK NUMBER from Project Gutenberg!") # https://www.gutenberg.org/ebooks/2554.txt.utf-8 as ex
                print("For example, to read/type Crime and Punishment, you would enter the EBOOK code of 2554!")
                try:
                    ebook_num = int(input("Enter the EBOOK Code ~> "))
                    while ebook_num <= 0:
                        ebook_num = int(input("That's not valid. Enter the EBOOK Code  ~> "))
                except ValueError:
                    print("...A NUMBER. If you'd like to quit, then just say it.")
                    continue
                    # after 30 mins, the audio file decided to upload
                
                # so im gonna be doing like 3 different try/except, since i want all of them to except different things (if u get what i mean kinda)

                try:
                    url = f"https://www.gutenberg.org/ebooks/{ebook_num}.txt.utf-8"
                    print("Downloading your book....")
                    with urllib.request.urlopen(url, timeout=10) as chopped:
                        text = chopped.read().decode() # MIGHT have to decode, im not gonna tho bc i believe its irrelevant
                    # decoding ended up being very relevant..... thank you to https://stackoverflow.com/questions/63650721/typeerror-a-bytes-like-object-is-required-not-str-when-im-inputting-command this forum from years ago
                    print(f"Successfully downloaded EBOOK with code {ebook_num}")
                    # idk much on how to ignore the gutenberg big license thing, so i mean.... i guess we an just make the user type it?
                    paragraphs = text.split('\n') # big issue i see is that some books have MASSIVE paragraphs
                    print(f"I found {len(paragraphs)} paragraphs total...")
                except Exception:
                    print("Oh no!!! There was a problem getting that book! Please check your internet connection, or try again later. :(")

                try:
                    while True:
                        start = int(input("What paragraph would you want to start from? (I'd recommend ~35, to skip the Project Gutenberg additions) "))
                        if start <= 0:
                            print("Nope. That's not gonna be possible.")
                        else:
                            break
                except ValueError:
                    print("You could at least TRY to follow the instructions.")

                print("Alright, it's typing time! (tm)")
                garb = input("Press ENTER when ready...")

                try:
                    # add in up here 2 vars for avg wpm
                    print("Press CTRL + C to QUIT.")
                    for paragraph in paragraphs[(start-1):]:
                        if paragraph.strip() == "":
                            continue # SINGULAR RARE CONTINUE REFERENCE
                    # for WHO knows what reason, I have to keep signing in and in and into github over and over and over again
                    # GENUINELY just keep me signed in, nobody wants to hack me
                        else:
                            while True:
                                print(paragraph)
                                start = time.time() # seconds since 1970???
                                response = input("~> ") # i messed up the bash typing sign, so fix that later maybe
                                response = response.strip()
                                paragraph = paragraph.strip()
                                if response == paragraph:
                                    total = time.time() - start
                                    # i think its just gonna display average wpm between all paragraphs
                                    print(f"WPM of {(len(response) / 5) / (total / 60)}")
                                    break
                                print("That's incorrect, try again!")
                                # might make incorrect sentences count as a penalty to discourage spamming
                except KeyboardInterrupt:
                    print("Nice job!")
                    # ok now for some reason all of input validation is bugging out

            elif choice == 4: # art/music is in, so now im gonna make ~5 games
            # i think i might just want the computer to always lose so that the player feels acomplished
                games = ["Wordle", "Wizard Duels", "Asteriods", "Hacking Spree", "Oh no, I lost my Words!(tm)"]
                #print("A game? We have many of those. But you don't get to pick! I'll choose first...")
                print("Ahaha? A game? Wordle, of course!")
                print("But I'm tired of you guys guessing, I wanna feel how it wins.")
                # yeah no im making seperate files for this one, next time ill actually def all of this into funcs
                mainloop()

        else:
            print("Thats not within the range!")

typering() # i honestly shouldve made this into funcs, this is getting so ugly :(
# the main issue (other than modularity) is the stupid local file management issue
# i dont remember if it was linux/win specific, but NOTE be wary of that
# NOTE NOTE NOTE
# PLEASE figure out how to ignore the project gutenberg preface
# theres also a small issue with some paragraphs being too long
# NOTE NOTE NOTE try splitting them by end of sentence? im not sure how to handle that