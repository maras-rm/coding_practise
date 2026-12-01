# Challenge: Write a function to replace each letter in a string with its position in the alphabet.

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/replace-letters/info

def replace_with_position(s):
    # The alphabet
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    # a var for num rep of the letters
    nr = ''

    # for every letter in the string
    for letter in s:
        # find that letters position in the alphabet (+1 - as index starts at 0)
        pos = alphabet.index(letter) + 1
        # add the pos num to the var
        nr = nr + str(pos) + ' '

    # return the string of char number pos from the alphabet, which equals the string
    return(nr)

if __name__ == "__main__":
    print(replace_with_position('hello')) # '8 5 12 12 15'