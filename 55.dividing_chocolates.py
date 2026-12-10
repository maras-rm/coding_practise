# Challenge: Write a func to divide a certain number of chocolates among a group of children
# Define a func that takes 2 ints, number of chocos, and number of children
# Inside the func - divide the num of choco by num of children
# Return the num of choco each child will get and the remaining chocolate if any

# Challenge can be found here: https://app.programiz.pro/community-challenges/preview/divide-chocolates/info

def divide_chocolates(chocolates, children):
    # divided - whole number = chocolate everyone gets
    ammount = chocolates//children
    print('Each child gets: ' + str(ammount) + ' chocolates.')

    # the remainder is how many left
    a = chocolates%children

    # if there is no remainder, all the choco has been shared
    if (a == 0):
        print("No chocolates remaining")
    # else if there is a remainder, that is how many choco is left
    else:
        print('Remaining: ' + str(a))

if __name__ == "__main__":
    divide_chocolates(10,3) # Each child gets: 3  // Remaining: 1
    divide_chocolates(10,2) # Each child gets: 5  // No chocolates remaining
    divide_chocolates(10,4) # Each child gets: 2  // Remaining: 2
