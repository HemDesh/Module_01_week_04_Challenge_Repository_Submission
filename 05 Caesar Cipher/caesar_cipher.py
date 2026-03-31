def caesar_cipher(mytxt,mynum):
    alpha_list_small =["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    alpha_list_big   =["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
    if mynum > 26:
        mynum = 26
    elif mynum < 0:
        mynum = 0
    words = list(mytxt)
    new_text = ""
    for i in words:
        go_for_big = False
        try:
            i1 = alpha_list_small.index(i)
            i2 = i1 + mynum
            if i2 >= 25:
                i2 = i2-26
            new_text += alpha_list_small[i2]
        except:
            go_for_big = True
        
        if go_for_big :
            try:
                i1 = alpha_list_big.index(i)
                i2 = i1 + mynum
                if i2 >= 25:
                    i2 = i2-26
                new_text += alpha_list_big[i2]
            except:
                new_text += i

    return new_text

mytxt = input("Enter your text to convert to Caesar Cipher : ")
mynum = int(input("Enter how many characters to consider : "))

print ("")
print (f"Your output is : {caesar_cipher(mytxt,mynum)}")
