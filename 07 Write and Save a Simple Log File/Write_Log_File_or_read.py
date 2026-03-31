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
        with open("log.txt","r") as file:
            print(file.read())
    except:
        print ("File log.txt doesn't exist")
    

print("")
print("Type 1 to read log 2 to write new log : ")
while True:
    try:
        myinput = int(input())
        if myinput == 1 or myinput == 2:
            break
    except:
        continue
if myinput == 2:
    print("")
    mylog = input("Type your log : ")
    print("")
    write_log (mylog) 
    print (f"Your log is added to file log.txt")
    print("")
else:
    read_log()
