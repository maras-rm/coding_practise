# Challenge: Write a function to convert a bird name into 4 lettered bird codes.
# Define a func that takes string as input
# - inside func split the brid names into words
# - if there is only one word take first 4 letters
# - if there are 2 words - take the first 2 letters of each word
# - if there are 3 or more: take first letter from each of the first 3 words and add the first letter of the last word
# return 4 letter bird code in uppercase

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/code-bird/info

def bird_code(name):
    # if bird name is more than one word - is split by space
    birdSplit = name.split(" ")

    # var to keep track of bird code
    birdCo = ''

    # if there is only one word in bird name takes first 4 letters of word
    if (len(birdSplit) == 1):
        birdCo = birdSplit[0][:4]

    # if there is two word in bird name takes 1st 2 letters of each word
    elif (len(birdSplit) == 2):
        birdCo = birdSplit[0][:2] + birdSplit[1][:2] 

    # else takes letter from first 3 words and then from the last word
    else:
        birdCo = birdSplit[0][:1] + birdSplit[1][:1] + birdSplit[2][:1] + birdSplit[-1][:1] 
        
    # Returns bird code in upper case
    return(birdCo.upper())

if __name__ == "__main__":
    print(bird_code("Northern")) # NORT
    print(bird_code("Northern Cardinal")) #NOCA
    print(bird_code("Northern Cardinal bird")) # NCBB
    print(bird_code("Northern Cardinal red orange bird")) # NCRB