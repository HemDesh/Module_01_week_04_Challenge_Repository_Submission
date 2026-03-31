def find_max(list_num):
    err = ""
    max_num =  0
    max_index = 0
    if len(list_num) == 0:
        err= "-- The list is empty"
    else:
        max_num = list_num[0]
        max_index = 0
        # enumerate to get element and it's index in the list
        for i, item in enumerate(list_num):
            if item > max_num :
                max_num = item
                max_index = i
    return max_num, max_index, err


def find_max_while(list_num):
    err = ""
    max_num = 0
    max_index = 0
    if len(list_num) == 0:
        err = "-- The list is empty"
    else:
        max_num = list_num[0]
        max_index = 0
        i = 0
        while i < len(list_num):
            item = list_num[i]
            if item > max_num :
                max_num = item
                max_index = i
            i += 1
    return max_num, max_index, err



print ("")
list_num = list(map(int,input("Enter list of numbers to find the maxmimum number (separate by space)").split()))
print ("")
max_num, max_index,err = find_max(list_num)
print (f"{err} Maxmimum number is {max_num} & Its index is {max_index}")
print ("")
max_num, max_index,err = find_max_while(list_num)
print (f"While logic {err} - Maxmimum number is {max_num} & Its index is {max_index}  ")
print ("")
