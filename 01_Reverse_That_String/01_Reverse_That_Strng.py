# 1 using list
def using_list(mytxt):
    myset = []
    # store single character in list
    for n in range(len(mytxt)):
        myset.append(mytxt[n:n+1])

    newtxt = ""
    # run the for loop for list in reverse order using -1
    for i in range(len(myset),0,-1):
        newtxt += myset[i-1]
        
    return newtxt

# 2 for loop in reverse range(start:end:step)
def reverse_range(mytxt):
    newtxt = ""
    for n in range(len(mytxt),0,-1):
        newtxt += mytxt[n-1:n]
    return newtxt

# 3 string slicing with -1
def string_slicing(mytxt):
    newtxt = mytxt[::-1]
    return newtxt

print ("")
mytxt = input("Enter the text that you want to reverse...")

print ("")
print ("There are so many ways we can reverse the string")

# 1 using list
print ("")
print (f"1 Revrse That String using list : {using_list(mytxt)}")

# 2 for loop in reverse range(start:end:step)
print ("")
print (f"2 Revrse That String using for loop in reverse range : {reverse_range(mytxt)}")

# 3 string slicing with -1
print ("")
print (f"3 Revrse That String using string slicing with -1 : {string_slicing(mytxt)}")
print ("")
