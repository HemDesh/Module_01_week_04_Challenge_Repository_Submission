# 1 Reverse That String ignoring some characters
def is_palindrome(mytxt):
    exclude_list = [" ","!","?"]
    mylist = []
    for n in range(len(mytxt)):
        if not mytxt[n:n+1] in exclude_list:
            mylist.append(mytxt[n:n+1])

    newtxt1 = ""
    for i in range(len(mylist)):
        newtxt1 += mylist[i]

    newtxt2 = ""
    for i in range(len(mylist),0,-1):
        newtxt2 += mylist[i-1]
    
    if newtxt1.lower() == newtxt2.lower():
        return "True"
    else:
        return "False"


print ("")
mytxt = input("Enter the text to check if it is Palindrome (will check only alphanumeric values) ")

print ("")
print ("After considering only alphanumeric values and comparing original case, the result is")
print (f"Is the string is palendrome ? {is_palindrome(mytxt)}")
print ("")


