print ("Custom fizz buzz game")
print ("")
counter = 0
mydict = {}
while True:
    while True:
        try:
            mynum = int(input("Enter number : "))
            print ("")
        except:
            print ("Type valid number")
        mytxt = input("Enter Text : ")
        print ("")
        try:
            x = mydict[mytxt]
            print ("The text was already entered, try again")
        except:
            break
       
    mydict [mytxt] = mynum
    myresp = input("Type Y to continue for the next number : ")
    print ("")
    if myresp.lower() == "y":
        counter += 1
    else:
        # print (mydict)
        break
while True:
    try:
        range_number = int(input("Type the number upto which you want to test the fizzbuzz : "))
        print ("")
        break
    except:
        print ("Type valid value...")


for n in range(1,range_number):
  chknum = n  
  result = ""
  for key,value in mydict.items():
     while chknum % value == 0:
        chknum /= value
        result += key

  if result and chknum == 1:
    print (result)
  else:
    print (n)

