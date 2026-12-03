# Challenge: Write a function to split a list into chunks of a specified size.

# Challenge can be found here: https://app.programiz.pro/community-challenges/preview/list-chunking/info

def chunk_list(lst, n):
    # The list of lists var
    overall = []

    # while the length of the list is not 0 (so items still in list)
    while (len(lst) != 0):
        # for i in range of grouping
        for i in range(1, n):
            # if grouping number is bigger than the amount left in the list
            if (n > len(lst)):
                # add to the list
                overall.append(lst)
                # empty list, so can leave while loop
                lst = []

            # else: take that many elements and add to overall list
            else:
                a = lst[:n]
                overall.append(a)
                # take out those from the list
                lst = lst[n:]

    # return overall sectioned list
    return(overall)

if __name__ == "__main__":
    print(chunk_list([1,2,3,4,5] , 2)) # [[1,2], [3,4] , [5]]
    print(chunk_list([1,2,3,4,5] , 3)) # [[1,2,3], [4,5] ]