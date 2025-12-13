def make_hangman(secret_word):
    guesses=[]
    def hangman_closure(letter):
        guesses.append(letter)
        guessed_letters=secret_word
        
        for char in secret_word:
            if char not in guesses:
                guessed_letters=guessed_letters.replace(char, "_")
        print(guessed_letters==secret_word)
        return guessed_letters==secret_word

    while hangman_closure:
        letter=str((input('What letter do you want to guess?'))).lower()
        hangman_closure(letter)
    return hangman_closure
#save func ref then ref

# user prompted to guess
#while hangman closure is not true-> run it again

#this is not a decorator rewrite to actually call nested func
      
secret_word=str(input('What is the hangman word?')).lower()
make_hangman(secret_word)

#unable to get nested function to run 

# def make_hangman(secret_word):
#     guesses=[]
#     def hangman_closure(letter):
#         print('boom')
#         # letter=str((input('What letter do you want to guess?'))).lower()
#         guesses.append(letter)
        
#         guessed_letters=secret_word

#         for char in secret_word:
#             if char not in guesses:
#                 guessed_letters.replace(char, "_", 1)
#         #possible draw back if there are duplicates chat
#         print(guessed_letters)
#         if guessed_letters == secret_word:
#             return True
#     return hangman_closure

