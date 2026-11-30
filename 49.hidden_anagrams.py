# Challenge: write a function to find a hidden anagram in a given string.
# define a function that takes 2 strings as input - 1. text to search, 2. the anagram to find.
# inside function iterate over text and check if a substring of the first string is a anagram of second string.
# return the first found anagram. if no anagram is found, return 'Anagram not found'

# Challenge found: https://app.programiz.pro/community-challenges/preview/hidden-anagram/info

def find_anagram(text, word):
    # make a list of word without space
    opposite = text.split()
    flag = True

    # for every word in array of opposite
    for w in opposite:
        # If length of the word is not the same can not be a anagram so skip
        if (len(w) != len(word)):
            continue
        else:
            # for every letter in the word we are looking for
            for letter in word:
                # if that letter is present in the word contine
                if (letter in w):
                    flag = True
                    continue
                # if not present that word is not a anagram so it can quit that loop
                else: 
                    flag = False
                    break

            # if after every letter a match is found it returns the word
            if (flag == True):
                return(w)

    # if not found     
    if flag == False:
        return("Anagram not found")
    


if __name__ == "__main__":
    print(find_anagram('The quick brown fox jumps over the lazy dog', 'god'))