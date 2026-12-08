# Challenge: write a function to check if a number is abundant or not
# a abundant number is a number that is smaller than the sum of its proper divisiors (excluding itself)
# return true if the number is abundant otherwise false

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/abundant-numbers/info

def is_abundant(n):
    listOfDivisors = []
    # for every num starting from 1 to 1 minue n
    for i in range(1, n-1):
        # if it is a divisor add to the list of divisors
        if (n % i == 0):
            listOfDivisors.append(i)

    sumOfDivisors = 0
    # for every number that is a divisor add to the sum of divisor var
    for num in listOfDivisors:
        sumOfDivisors += num
    
    # if the sum of divisors is bigger than n then n is a abundant num
    if (sumOfDivisors > n):
        return True
    # else it is not a abundant number
    else:
        return False

if __name__ == "__main__":
    print(is_abundant(12)) # True