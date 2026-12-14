# main game goal is where you come up with a word, and computer tries to guess
# NOTE ALL WORDS MUST BE ON A WORDLIST!!!!!! 
# the wordlist might just be from some rando site, wwell see
# thanks to stanford https://www-cs-faculty.stanford.edu/~knuth/sgb-words.txt
import random
import colorama
# now we finally can make the game look nice
import sys
import os

def resource_path(filename):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, filename)

def init_list():
    with open(resource_path("sgb-words.txt")) as f:
        words = []
        for line in f:
            word = line.strip().lower()
            words.append(word)

    return words
    # this gives us the entire wordlist as a LIST

def confirm_vowel(word):
    # mainly to be used for validating words for wordlist
    for letter in word:
        if letter in "aeiouy":
            return True
    return False

def choose_word(wordlist):
    print("(...You must choose a word.)")
    while True:
        word_suggestion = input("(What would a good word be..? (5 Letters, English)) ").strip().lower()
        # GREAT idea just droppped!!!! im gonn have users words be appended if not in word list :D
        if word_suggestion not in wordlist and len(word_suggestion) == 5 and word_suggestion.isalpha(): # not used isalpha in a while
            if confirm_vowel(word_suggestion):
                print(colorama.Fore.YELLOW + "(...Well, that's a new one! I'll add it in.)" + colorama.Style.RESET_ALL)
                with open(resource_path('sgb-words.txt', 'a')) as f:
                    f.write('\n' + word_suggestion)
                wordlist = init_list()
                print("- - - - - - - - - - - - - - - -")
                return word_suggestion, wordlist
                # since we would have to refresh the list now that theres a new word
            else:
                print(colorama.Fore.RED + "(...I don't think that's a word.)" + colorama.Style.RESET_ALL)
            
        elif word_suggestion in wordlist and len(word_suggestion) == 5:
            print(colorama.Fore.GREEN + "(Never wrong to go with the classics!)" + colorama.Style.RESET_ALL)
            return word_suggestion, wordlist # an iq too low
        
        print(colorama.Fore.RED + "(...You might need to count again. And make sure it's all LETTERS.)" + colorama.Style.RESET_ALL)

def computer_guess(past_guesses, wordlist, word, hints=None):
    if hints == None:
        print("This is gonna be easy!")
        print("Hmmm...")
        # maybe time.sleep, maybe not
        guess = random.choice(wordlist)
        past_guesses.append(guess)
        print(f"Alright! I bet the word must be {colorama.Fore.YELLOW + guess + colorama.Style.RESET_ALL}! Just tell me I'm right.")
        if guess == word:
            try:
                while True:
                    print("- - - - - - - - - - -")
                    confirm = input(f"So, is it {guess}? It is, right? (y/n) ").strip().lower()
                    if confirm == 'y':
                        print("YES! I knew I got it. I'm always right!")
                        return True, hints # since we expect 2 values to be returned no matter what (also bc im a chud )
                    else:
                        print(f"...I'm PRETTY sure you thought the word was {guess}. Don't TRY to play me.")
            except Exception as e:
                print("....You REALLY didn't wanna say I was right THIS BADLY?!?!")
                print("Just get OUT.")
                return False, hints
        else:
            print(f"My first guess is always the luckiest! I bet it's {guess}!")
            print("- - - - - - - - - - - - - - - - ")
            try:
                while True: 
                    confirm = input(f"So.... Is it {guess}?! This has to be right...! (y/n) ").lower().strip()
                    if confirm in ['y', 'n']:
                        break
                    print("It's just a N or a Y. ONE KEY.")
            except ValueError:
                print("So not fun.")

            if confirm == 'n':
                print("It.. wasn't?!?! No way.... ")
                print("Well, you better tell me what I got right...!")
                instruction_show = input("(...Should I check the rules for guidance?) (y/n) ")
                if instruction_show.lower().strip() != 'n':
                    print("(It's good to review things...)")
                    print("(I tell them how many GREEN they got, and where. GREEN is only if the letter of the word they guessed is the same letter, in the same spot, as my word.)")
                    print("(YELLOW on the other hand, is if the letter is in my word, but in the wrong spot in their guess.)")
                    print("(And GREY? Well, that's if the letter isn't in my word at all.)")
                else:
                    print("(Nope, this is gonna be easy.)")
                
                print(f"Well, I guessed {guess}")
                
                try:
                    while True:
                        feedback = input("(Enter five letters for the result (G = Green, Y = Yellow, X = Gray)) ").strip().lower()
                        valid = True
                        for letter in feedback:
                            if letter not in ['g', 'y', 'x']:
                                valid = False
                                break
                        if len(feedback) != 5:
                            valid = False
                        
                        if valid == False:
                            print("...Only enter 5 letters, using G, Y, and X")
                            continue
                        else:
                            break
                except ValueError:
                    print("Yeah no this should never run?")

                hints = {}
                for i in range(5):
                    pos_key = guess[i] + str(i+1)
                    if feedback[i] == "g":
                        hints[pos_key] = "green"
                    elif feedback[i] == 'y':
                        hints[pos_key] = "yellow"
                    else:
                        hints[pos_key] = "grey" # top ten pointless comparisons ong
                return None, hints

                # shouldve made a helper func to keep all this organised
            else:
                print("...I got it? Really?!")
                print("I knew I could get it! I AM the smartest processor in the WORLD after all!!!")
                return True, hints
                
            # idk just fun dialogue bc if the FIRST guess is right (statistically insane), just give the comp the win
    elif hints != None:
        # basic guide for the hints thing since ik im gonna forgot
        # hints is PROBABLY going to be a dict, where each letter will have a pos ke such as a5, c2
        possible_words = []
        for possible_word in wordlist:
            allowed = True
            if possible_word in past_guesses:
                continue # dumb to guess same word twice
            for key, value in hints.items(): # items unpacks properly
                letter = key[0] # a5, b3, etc
                position = int(key[1]) - 1 # 5 becomes 4, just for python indexes

                if value == "green" and possible_word[position] != letter:
                    allowed = False
                    break # we can just break

                if value == "yellow" and (possible_word[position] == letter or letter not in possible_word):
                    allowed = False
                    break
                    # letter shouldnt be in same spot, must be in the possible word
                    # YELLOW DOESNT WORK
                if value == "grey" and letter in possible_word:
                    allowed = False # yeah so i forgot ab inner loops lol
                    break
                    # grey should just NOT be in the word at all
                    # NOTE having multiple indices of A1/A3 being in the dict when A is just not in it seems inefficient
                    # probably try to find a different way to check w/o doing that

            if allowed:
                possible_words.append(possible_word) # possibe

        if not possible_words:
            print("You must've messed up! I can't think of any more words that fit your criteria...")
            return False, hints
        guess = random.choice(possible_words)
        past_guesses.append(guess)
        print(f".....I GOT IT! It must be {guess}! Am I right?!")        
        if guess == word:        
            confirm = input("I have a GOOD feeling about this one!! SO? IS IT RIGHT?! (y/n) ").strip().lower()
            if confirm not in ['y', 'n']:
                print("Whatever, I know I won.")
                return True, hints
            else:
                if confirm == 'y':
                    print("Of course I won. I'm me, after all.")
                if confirm == "n":
                    while True:
                        print("You need to say I won.")
                        agree = input("Just say YES. Say I WON. (y/n) ").strip().lower()
                        if agree == 'y':
                            print("There you go.")
                            return True, hints
        if guess != word:
            print("...Don't tell me, I know I must've gotten it wrong..")
            while True:
                feedback = input("(Enter five letters for the result (G = Green, Y = Yellow, X = Grey)) ").strip().lower()
                valid = True
                for letter in feedback:
                    if letter not in ['g', 'y', 'x']:
                        valid = False 
                        print("C'mon, the instructions can't be THAT hard to follow...")
                if len(feedback) != 5:
                    print("JUST five letters. Is it that difficult..?")
                elif valid == True:
                    break

            for i in range(5):
                pos_key = guess[i] + str(i+1)
                if feedback[i] == "g":
                    hints[pos_key] = "green"
                elif feedback[i] == "y":
                    hints[pos_key] = 'yellow'
                else:
                    hints[pos_key] = "grey"
            return None, hints
        
# small example for myself of the format of the hints dict
# hints = {
#         pos_key : status
#         a1 (A in slot 1) : green 
#         green (right letter, right slot)
#         yellow (right letter, wrong slot)
#         grey (wrong letter, wrong slot)

def mainloop():
    wordlist = init_list()
    word, wordlist = choose_word(wordlist)
    past_guesses = []
    hints = None

    try:
        for attempt in range(6):
            print("-- -- -- -- -- -- -- -- -- -- -- -- -- -- --")
            result, hints = computer_guess(past_guesses, wordlist, word, hints)
            print("-- -- -- -- -- -- -- -- -- -- -- -- -- -- --")
        if result:
            print("Wahooooo! I remain the undisputed best CPU!!")
        
        elif result == False:
            print("...You gave me BAD hints. This is all your fault.")
        else:
            print("I guess it's a tie...?")
    except TypeError:
        print("At any rate, lets get back to the chase.")
