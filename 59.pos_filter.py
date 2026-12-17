# Challenge: Write a function to filter and return only positive numbers from a list

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/positive-filter/info

def positive_filter(numbers):
    # list to keep track of pos numbers
    posNum = []
    # for every number in the list
    for n in numbers:
        # if that number is less than 0 = negative, so skip
        if n < 0 :
            continue
        # else add to the pos numbers list
        posNum.append(n)
    # return positive numbers list
    return posNum

if __name__ == "__main__":
    print(positive_filter([-1 , 2 , -3 , 4 , -5 ]))  #[2,4]