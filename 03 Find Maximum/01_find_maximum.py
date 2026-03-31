def find_max(list_num):
    max_num = list_num[0]
    for i in list_num:
        if i > 0 and i > max_num :
            max_num = i
        elif i < 0 and i > max_num :
            max_num = i
    return max_num

print ("")
list_num = list(map(int,input("Enter list of numbers to find the maxmimum number (separate by space)").split()))
print ("")
print (f"Maxmimum number is {find_max(list_num)}")
print ("")
