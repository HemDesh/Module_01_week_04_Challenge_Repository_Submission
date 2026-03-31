import os
from datetime import datetime

def calculator(myopt,mynum1,mynum2):
    mytxt = ""
    if myopt == 1:
        result = mynum1 + mynum2
        mytxt += "Addition "
    elif myopt == 2:
        result = mynum1 - mynum2
        mytxt += "Subtraction "
    elif myopt == 3:
        result = mynum1 / mynum2
        mytxt += "Division "
    elif myopt == 4:
        result = mynum1 * mynum2
        mytxt += "Multiplication "
    mytxt += "of " + str(mynum1) + " and " + str(mynum2) + " is " + str(result) 
    return mytxt


def input_opt():
    print ("")
    print ("1. Addition")
    print ("2. Subtraction")
    print ("3. Divide")
    print ("4. Multiplication")
    print ("5. Exit the calculator")
    print ("")
    while True:
        try:
            myopt = int(input("Type your option between 1 to 5 only : "))
            if myopt >=1 and myopt <= 5:
                break
        except:
            continue
    print ("")
    return myopt

def input_nums(myopt):
    while True:
        try:
            mynum1 = float(input("Type your Number 1 : "))
            break
        except:
            continue
    print ("")
    while True:
        try:
            mynum2 = float(input("Type your Number 2 : "))
            if myopt == 3 and mynum2 == 0:
                print ("You have selected Division so second number cannot be zero, try again")
            else:
                break
        except:
            continue
    print ("")
    return (mynum1,mynum2)

def save_result(myresult):
    if not os.path.exists("results.txt"):
        f = open("results.txt","x")
        f.close()
    with open("results.txt","a") as file:
        file.write ("[" + str(datetime.now()) + "] " + myresult + "\n" )
    print ("")
    print ("Your results are saved in results.txt file!!")

def disp_file():
    if not os.path.exists("results.txt"):
        print ("")
        print ("results.txt file does not exit")
    else:
        print ("")
        print ("Here are the past results...")
        with open("results.txt","r") as file:
            for line in file:
                print(line)

def start_calculator():
    while True:
        # get option from user
        myopt = input_opt()
        if myopt == 5:
            print ("Thank you for using the calculator!!")
            break
        else:
            # get two numbers from user
            mynum1, mynum2 = input_nums(myopt)
            # show the result
            myresult = calculator(myopt,mynum1,mynum2)
            print ("")
            print (myresult)
            print ("")
            while True:
                print ("Do you want to save the result in results.txt file? ")
                print ("Type")
                print ("Y to save result")
                print ("N to not to save")
                print ("D to display past results")
                savopt = input()
                savopt = savopt.lower()
                if savopt == "y" or savopt == "n" or savopt == "d" :
                    break
            if savopt == "y":
                print ("")
                save_result(myresult)
            elif savopt == "d":
                disp_file()


start_calculator()