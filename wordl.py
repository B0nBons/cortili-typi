# main game goal is where you come up with a word, and computer tries to guess
# NOTE ALL WORDS MUST BE ON A WORDLIST!!!!!! 
# the wordlist might just be from some rando site, wwell see
# thanks to stanford https://www-cs-faculty.stanford.edu/~knuth/sgb-words.txt

def init_list():
    with open("sgb-words.txt") as f:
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
            if confirm_vowel(word):
                print("(...Well, that's a new one! I'll add it in.)")
                with open('sgb-words.txt', 'a') as f:
                    f.write('\n' + word_suggestion)
                wordlist = init_list()
                break
                # since we would have to refresh the list now that theres a new word
            else:
                print("(...I don't think that's a word.)")
    return word

        elif word_suggestion in wordlist and len(word_suggestion) == 5:
            print("(Never wrong to go with the classics!)")
            break
        
        print("(...You might need to count again. And make sure it's all LETTERS.)")

def computer_guess(past_guesses, wordlist, word, hints=None):
    if hints == None:
        print("This is gonna be easy!")
        print("Hmmm...")
        # maybe time.sleep, maybe not
        guess = random.choice(wordlist)
        print(f"Alright! I bet the word must be {guess}! Just tell me I'm right.")
        if guess == word:
            try:
                while True:
                    confirm = input(f"So, is it {guess}? It is, right? (y/n) ").strip().lower()
                    if confirm == 'y':
                        print("YES! I knew I got it. I'm always right!")
                        return True
                    else:
                        print(f"...I'm PRETTY sure you thought the word was {guess}. Don't TRY to play me.")
            except Exception as e:
                print("....You REALLY didn't wanna say I was right THIS BADLY?!?!")
                print("Just get OUT.")
                return False
            # idk just fun dialogue bc if the FIRST guess is right (statistically insane), just give the comp the win
    elif hints != None:
        # basic guide for the hints thing since ik im gonna forgot
        # hints is PROBABLY going to be a dict, where each letter will have a pos ke such as a5, c2
        possible_words = []
        for possible_word in wordlist:
            if possible_word in past_guesses:
                continue # dumb to guess same word twice
            for key, value in hints:
                

# small example for myself of the format of the hints dict
# hints = {
#         pos_key : status
#         a1 (A in slot 1) : green 
#         green (right letter, right slot)
#         yellow (right letter, wrong slot)
#         grey (wrong letter, wrong slot)