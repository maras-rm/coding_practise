# Challenge: Write a function to help jump across an array
# The frog can only jump forward and it jumps from one number to the next higher number.
# Don't jump unless there's a higher number going forward
# return the total number of jumps

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/frog-jump/info

def frog_jump(numbers):
    # var for jumps made
    # var for the number to compare to
    jump = 0
    tracker = 0

    # for every number in the list
    for num in numbers:
        # if it is the first number - update tracker var
        if (numbers.index(num) == 0):
            tracker = num
        # if the num is biger than the tracker number - it can jump
        # update both vars
        elif (num > tracker):
            jump += 1
            tracker = num
    
    # return total num of jumps the frog can make
    return ('The frog made ' + str(jump) + ' jumps.')

if __name__ == "__main__":
    print(frog_jump([2,1,3,4])) # The frog made 2 jumps 
    # can jump from 2-3 and then 3-4 so makes 2 jumps
