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

def choose_word(wordlist):
    print("(...You must choose a word.)")
    word_suggestion = input("(What would a good word be..? (5 Letters, English)) ")
    # GREAT idea just droppped!!!! im gonn have users words be appended if not in word list :D
    if word_suggestion not in wordlist and len(word_suggestion) == 5 and word_suggestion.isalpha(): # not used isalpha in a while
        print("(...Well, that's a new one! I'll add it in.)")
        with open('sgb-words.txt', 'a') as f:
            f.write('\n' + word_suggestion)
        wordlist = init_list()
        # since we would have to refresh the list now that theres a new word
        
    elif word_suggestion in wordlist:
        print("(Never wrong to go with the classics!)")