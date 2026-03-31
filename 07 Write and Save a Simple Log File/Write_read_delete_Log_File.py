import os
from datetime import datetime

def create_file():
    if not os.path.exists("log.txt"):
        f = open("log.txt","x")
        f.close()

def write_log(mylog):
    create_file
    mylog = "[" + str(datetime.now()) + "] " + mylog 
    with open("log.txt","a") as file:
        file.write(mylog + "\n")

def read_log():
    try:
        print ("This is your log as of today....")
        with open("log.txt","r") as file:
            print(file.read())
    except:
        print ("File log.txt doesn't exist")

def delete_log():
    if os.path.exists("log.txt"):
        os.remove("log.txt")
        return "log.txt file is deleted ...."
    else:
        return "File log.txt doesn't exist"


print("")
print("Type 1 - write new log, 2 - read log OR 3 - delelte log file : ")
while True:
    try:
        myinput = int(input())
        if myinput >= 1 and myinput <= 3:
            break
    except:
        continue

print("")
if myinput == 1:
    mylog = input("Type your log : ")
    write_log (mylog) 
    print (f"Your log is added to file log.txt")
    print("")
elif myinput == 2:
    read_log()
else:
    print (delete_log())
