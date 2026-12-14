# Challenge: Write a function to create a numeric seesaw
# For an int as input return a list of numbers from 1 to that number and then back down to 1

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/numeric-seesaw/info

def numeric_seesaw(n):
    numList = []

    for i in range (n):
        # first num in the list 
        if (len(numList) == 0 ):
            numList.append(i+1)
            numList.append(i+1)
        
        elif ((i+1) == n):
            # add only once - as is middle numer of seesaw
            elToAdd = [i+1]
            numList = numList[:len(numList)//2] +  elToAdd  + numList[len(numList)//2:]
        
        
        # add to the middle of the list - add twice so would be on both ends
        else: 
            elToAdd = [i+1]
            numList = numList[:len(numList)//2] +  elToAdd + elToAdd + numList[len(numList)//2:]
 
    # return the seesaw numbers
    return numList

if __name__ == "__main__":
    print(numeric_seesaw(5))