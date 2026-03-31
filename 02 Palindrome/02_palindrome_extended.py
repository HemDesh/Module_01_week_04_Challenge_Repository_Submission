# 1 Reverse That String ignoring some characters
def is_palindrome(mytxt):
    # create include list
    include_list = ["0","1","2","3","4","5","6","7","8","9"
                    "A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z",
                    "a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"
                    ]
    mylist = []
    for n in range(len(mytxt)):
        if mytxt[n:n+1] in include_list:
            mylist.append(mytxt[n:n+1])

    # Original text only included characters
    newtxt1 = ""
    for i in range(len(mylist)):
        newtxt1 += mylist[i]

    # Reverse text 
    newtxt2 = ""
    for i in range(len(mylist),0,-1):
        newtxt2 += mylist[i-1]

    if newtxt1 == newtxt2:
        return "Yes, it's a palindrome!"
    else:
        return "No, it's not a palindrome"


print ("")
mytxt = input("Enter the text to check if it is Palindrome (will check only alphanumeric values) ")

print ("")
print ("After considering only alphanumeric values and comparing original case, the result is")
print ("")
print (f"Is the string is palendrome ? {is_palindrome(mytxt)}")
print ("")


