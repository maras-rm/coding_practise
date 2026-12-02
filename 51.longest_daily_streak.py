# Challenge: Write a function to find the longest daily streak of a habit
# define a function taht takes a list of bool as input where t = habit was done and F = it was not
# inside the function count the number of consecutive T vals and return the len of longest streak

# challenge can be found here: https://app.programiz.pro/community-challenges/preview/longest-daily-streak/info

def longest_streak(habit):
    # count var is to count Trues
    count = 0
    # retainer var = is to have the longest streak
    retainer = 0

    # for every day of habit
    for i in range(len(habit)):
        # if the habit was achieved the counter is increased
        if habit[i] == True:
            count +=1
        # if habit was not done
        else:
            # the current count is higher than the highest record in streaks - retainer is updated
            if (count > retainer):
                retainer = count
            # count is reset
            count = 0

    # If at the end the count is higher than retainer that is updated
    if (count > retainer):
        retainer = count
    
    # The highest streak count is returned
    return retainer

if __name__ == "__main__":
    print(longest_streak([True, True, False, True, True, True]))# 3
    print(longest_streak([True, True, True, True, True, True])) # 6