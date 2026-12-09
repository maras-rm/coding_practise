# Challenge: write a function to represent the intensity of an explosion.

# Define a function that takes a string as input.
# Inside the function, repeat each character in the string based on its position (1-indexed)
# return the resulting string representing the explosion intensity

# challenge can be found: https://app.programiz.pro/community-challenges/preview/explosion-intensity/info


def explosion_intensity(s):
    # var to keep track of the word
    intenseString = ''

    # for the length of the word (which will help for index and how many times to add letter)
    for i in range(len(s)):
        # for the amount of times that letter should be added (+1 - cos indexing starts at 0)
        for j in range(i+1):
            # add the letter
            intenseString += s[i]

    # return the intesified word
    return(intenseString)

if __name__ == "__main__":
    print(explosion_intensity('Boom'))