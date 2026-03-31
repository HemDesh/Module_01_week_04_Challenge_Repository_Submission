print ("Type only ")
print ("Fizz and/or Buzz and/or Bang")
print ("")
while True:
    mytxt = input("Type text to find the corresponding number : ")
    if len(mytxt)%4 == 0:
        fzcnt=0
        bzcnt=0
        bgcnt=0
        mynum = len(mytxt)+1
        baltxt = mytxt
        # print (baltxt)
        fzbz_found = True
        for i in range(1,mynum):
            if i%4 == 0:
                fzbzbn = baltxt[0:4]
                if fzbzbn == "Fizz":
                    fzcnt += 1
                elif fzbzbn == "Buzz":
                    bzcnt += 1
                elif fzbzbn == "Bang":
                    bgcnt +=1
                else:
                    fzbz_found = False

                if fzbz_found == True:
                    # print (baltxt)
                    baltxt = baltxt[4:len(baltxt)]
                    # print (baltxt)
                else:
                    print ("Please type valid values only")
                    break
        if fzbz_found == True:
            break
    else:
        print ("Please type valid values only")

finalnum = 0
if fzcnt !=0:
    for i in range (fzcnt):
        if finalnum != 0:
            finalnum *= 3 
        else:
            finalnum = 3 
if bzcnt !=0:
    for i in range (bzcnt):
        if finalnum != 0:
            finalnum *= 5
        else:
            finalnum = 5 
if bgcnt !=0:
    for i in range (bgcnt):
        if finalnum != 0:
            finalnum *= 7
        else:
            finalnum = 7 
print ("")
print (f"The answer is {finalnum}")
print ("")
