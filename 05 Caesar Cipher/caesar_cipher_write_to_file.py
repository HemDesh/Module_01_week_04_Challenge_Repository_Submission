def caesar_cipher(mytxt,mynum, myoper):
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

    return write_file(mytxt, new_text,myoper)

def write_file(mytxt,new_text,myoper):
    if myoper == 1:
        try:
            with open("caesar_cipher.txt","x") as file:
                file.write ("The word " + mytxt + " is Converted to " + new_text+"\n")
            return "File caesar_cipher.txt is created and your message is written in the file" 
        except:
            return "Can not write in the file caesar_cipher.txt" 
    elif myoper == 2:
        try:
            with open("caesar_cipher.txt","w") as file:
                # file.write (new_text+"\n")
                file.write ("The word " + mytxt + " is Converted to " + new_text+"\n")
            return "File caesar_cipher.txt is created and your message is written in the file" 
        except:
            return "Can not write in the file caesar_cipher.txt" 
    elif myoper == 3:
        try:
            with open("caesar_cipher.txt","a") as file:
                # file.write (new_text+"\n") 
                file.write ("The word " + mytxt + " is Converted to " + new_text+"\n")
            return "Your message added in the file caesar_cipher.txt is created" 
        except:
            return "Can not find the file caesar_cipher.txt" 


mytxt = input("Enter your text to convert to Caesar Cipher : ")
while True:
    try:
        mynum = int(input("Enter how many characters to consider : "))
        break
    except:
        continue

while True:
    try:
        myoper = int(input("Enter 1 to Create new file (do not overwrite), 2 to Overwrite file, 3 to Append : "))
        break
    except:
        continue

print ("")
print (caesar_cipher(mytxt,mynum,myoper))
