# 1 Reverse That String ignoring some characters
def ignore_sp_chars(mytxt):
    # create list without whitespaces and special characters
    exclude_list = [" ","!","?"]
    mylist = []
    for n in range(len(mytxt)):
        if not mytxt[n:n+1] in exclude_list:
            mylist.append(mytxt[n:n+1])

    # convert list to text
    newtxt = ""
    for i in range(len(mylist),0,-1):
        newtxt += mylist[i-1]
        
    return newtxt


# 2 Reverse List and string both
def using_list(mytxt_list):
    # step 1 reading the list in the reverse order
    newtxt = "" 
    for n in range(len(mytxt_list),0,-1):
        # step 2 reverse the current string in the list 
        newtxt += mytxt_list[n-1][::-1]
        if n-1 != 0:
            # step 3 add comma if this is not the last element in the list
            newtxt += ","
    return newtxt


print ("")
mytxt = input("Enter the text that you want to reverse (ignore some characters like whitespace, ! & ?) ")


# 1 ignoring white spaces or punctuations
print ("")
print (f"1 Revrse That String ignoring some character : {ignore_sp_chars(mytxt)}")


# 2 Reverse List and string both
print ("")

mytxt_list = input("Enter the text separated by , that you want to test...").split(",")

print ("")
print (f"1 Reverse That String both for list and string : {using_list(mytxt_list)}")


